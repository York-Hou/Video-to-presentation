import os
import sys

# 确保项目根目录加入 Python 路径
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import cv2
from source_code.video_processor import VideoFrameProcessor
from source_code.slide_text_recognizer import MockRecognizer
from source_code.presentation_builder import PresentationBuilder
from source_code.exporter import Exporter
from source_code.config import VIDEO_PATH, OUT_DIR, OUT_MD, FRAME_STEP

def main():
    print(f"--- Video to Presentation Service 开始运行 ---")
    print(f"视频路径: {VIDEO_PATH}")

    if not os.path.exists(VIDEO_PATH):
        print(f"[ERROR] 视频文件不存在: {VIDEO_PATH}")
        return

    # 创建输出目录
    os.makedirs(OUT_DIR, exist_ok=True)

    # ==================== 核心处理对象 ====================
    processor = VideoFrameProcessor(VIDEO_PATH)
    recognizer = MockRecognizer()
    builder = PresentationBuilder()
    exporter = Exporter()

    # ==================== Step 1: 抽帧（已去重） ====================
    print(f"Step 1: 正在提取帧 (step={FRAME_STEP})...")
    frames = processor.extract_frames(step=FRAME_STEP)

    if not frames:
        print("[WARNING] 没有提取到任何帧！")
        return

    # ==================== Step 2: 处理每一帧（精确裁剪） ====================
    print(f"Step 2: 正在精确裁剪并保存图片...")
    slides = []

    for idx, frame in frames:                     # <--- 这里就是您要的 for 循环
        # 使用您提供的精确裁剪比例
        cropped = processor.detect_and_crop(frame)

        # 保存高质量图片
        img_name = f"frame_{idx}_crop.png"
        img_path = processor.save_frame(cropped, img_name, OUT_DIR)

        # 生成 Slide 对象
        slide = recognizer.recognize(cropped, None)
        slide.title = f"Slide at Frame {idx}"
        slide.image_path = f"source_code/outcomes/{img_name}"
        slides.append(slide)

        if len(slides) % 10 == 0:
            print(f"  已处理 {len(slides)}/{len(frames)} 帧")

    # ==================== Step 3: 生成 Marp 文件 ====================
    print(f"Step 3: 正在生成 Marp 演示文稿...")
    md_content = builder.build_marp(slides)
    exporter.export_markdown(OUT_MD, md_content)

    print(f"--- 处理完成！共生成 {len(slides)} 张幻灯片 ---")
    print(f"演示文稿已保存至: {OUT_MD}")
    print(f"图片保存在: {OUT_DIR}")

if __name__ == "__main__":
    main()