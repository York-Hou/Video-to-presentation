import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VIDEO_PATH = os.path.join(BASE_DIR, "source_code", "video_test.mp4")
OUT_DIR = os.path.join(BASE_DIR, "source_code", "outcomes")
OUT_MD = os.path.join(BASE_DIR, "presentation.md")

# ==================== 关键参数（已按您的视频优化） ====================
FRAME_STEP = 60                    # 抽帧间隔
TOP_CROP_RATIO = 0.05              # 上方黑边裁剪比例
BOTTOM_CROP_RATIO = 0.97           # 下方保留比例（裁掉下方黑边）
RIGHT_CROP_RATIO = 0.82            # 左侧 PPT 保留宽度（去掉右边讲师）
MIN_HASH_DIFF = 8                  # 哈希差异阈值（去重强度，可调 5~12）
# ====================================================