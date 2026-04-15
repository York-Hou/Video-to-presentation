import os
import sys

# Ensure the project root is in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List
import cv2
from source_code.video_processor import VideoFrameProcessor
from source_code.slide_text_recognizer import MockRecognizer
from source_code.presentation_builder import PresentationBuilder
from source_code.exporter import Exporter
from source_code.config import OUT_DIR, BASE_DIR

app = FastAPI(title="Video to Presentation Service")

VIDEOS = []
PRESENTATIONS = []

# Directory configuration
FRAMES_DIR = OUT_DIR

class VideoRequest(BaseModel):
    filename: str

class PresentationRequest(BaseModel):
    video_id: int

def process_video_task(video_id: int, video_filename: str, presentation_id: int):
    """Actual processing logic shared with main.py"""
    video_path = os.path.join(BASE_DIR, "source_code", video_filename)
    if not os.path.exists(video_path):
        # Find presentation and mark it as failed (in a real app)
        return

    os.makedirs(FRAMES_DIR, exist_ok=True)
    
    processor = VideoFrameProcessor(video_path)
    recognizer = MockRecognizer()
    builder = PresentationBuilder()
    exporter = Exporter()

    slides = []
    try:
        frames = processor.extract_frames(step=60)
        for idx, frame in frames:
            # 使用新的裁剪逻辑
            cropped = processor.detect_and_crop(frame)

            img_name = f"video_{video_id}_frame_{idx}.png"
            img_path = processor.save_frame(cropped, img_name, FRAMES_DIR)

            slide = recognizer.recognize(cropped, None)
            slide.image_path = f"source_code/outcomes/{img_name}"
            slides.append(slide)

        md_content = builder.build_marp(slides)
        output_file = f"presentation_{video_id}.md"
        exporter.export_markdown(os.path.join(BASE_DIR, output_file), md_content)
        
        # Update presentation status
        for p in PRESENTATIONS:
            if p["id"] == presentation_id:
                p["status"] = "completed"
                p["output_file"] = output_file
                break
    except Exception as e:
        for p in PRESENTATIONS:
            if p["id"] == presentation_id:
                p["status"] = f"error: {str(e)}"
                break

@app.get("/")
async def root():
    return {"message": "Hello World. Welcome to the Video to Presentation API!"}

@app.get("/api/v1/videos")
async def get_videos():
    return VIDEOS

@app.post("/api/v1/videos")
async def add_video(req: VideoRequest):
    video_id = len(VIDEOS) + 1
    item = {"id": video_id, "filename": req.filename}
    VIDEOS.append(item)
    return item

@app.get("/api/v1/presentations")
async def get_presentations():
    return PRESENTATIONS

@app.post("/api/v1/presentations/generate")
async def generate_presentation(req: PresentationRequest, background_tasks: BackgroundTasks):
    video = next((v for v in VIDEOS if v["id"] == req.video_id), None)
    if video is None:
        raise HTTPException(status_code=404, detail="Video not found")

    presentation_id = len(PRESENTATIONS) + 1
    result = {
        "id": presentation_id,
        "video_id": req.video_id,
        "status": "processing"
    }
    PRESENTATIONS.append(result)
    
    # Start processing in background
    background_tasks.add_task(process_video_task, video["id"], video["filename"], presentation_id)
    
    return result

@app.get("/api/v1/presentations/{presentation_id}")
async def get_presentation(presentation_id: int):
    item = next((p for p in PRESENTATIONS if p["id"] == presentation_id), None)
    if item is None:
        raise HTTPException(status_code=404, detail="Presentation not found")
    return item
