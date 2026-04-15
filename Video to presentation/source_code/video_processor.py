import cv2
import numpy as np
import os
from PIL import Image
from source_code.config import (
    TOP_CROP_RATIO, BOTTOM_CROP_RATIO, RIGHT_CROP_RATIO,
    MIN_HASH_DIFF
)

class VideoFrameProcessor:
    def __init__(self, video_path: str):
        self.video_path = video_path
        self.prev_hash = None

    def _compute_hash(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (8, 8))
        mean = np.mean(resized)
        hash_val = (resized > mean).flatten().astype(np.int8).tobytes()
        return hash_val

    def extract_frames(self, step: int = 60):
        cap = cv2.VideoCapture(self.video_path)
        if not cap.isOpened():
            raise FileNotFoundError(f"无法打开视频: {self.video_path}")

        frames = []
        index = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            if index % step == 0:
                current_hash = self._compute_hash(frame)
                if self.prev_hash is not None:
                    diff = sum(a != b for a, b in zip(self.prev_hash, current_hash))
                    if diff < MIN_HASH_DIFF:
                        index += 1
                        continue

                frames.append((index, frame))
                self.prev_hash = current_hash

            index += 1

        cap.release()
        print(f"[OK] 共提取 {len(frames)} 帧（已自动去重）")
        return frames

    def detect_and_crop(self, frame):
        h, w = frame.shape[:2]
        top = int(h * TOP_CROP_RATIO)
        bottom = int(h * BOTTOM_CROP_RATIO)
        right = int(w * RIGHT_CROP_RATIO)
        cropped = frame[top:bottom, 0:right]
        return cropped

    def save_frame(self, frame, filename: str, save_dir: str):
        os.makedirs(save_dir, exist_ok=True)
        save_path = os.path.join(save_dir, filename)

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(rgb_frame)
        pil_img.save(save_path, quality=95)

        print(f"[OK] 已保存: {filename}")
        return save_path