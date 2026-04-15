"""
VisionSpeak Configuration
Central configuration for all application settings.
"""

import os
from pathlib import Path

# ── Project Paths ──────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

# ── Model Settings ─────────────────────────────────────────────────────────────
MODEL_PATH = str(MODELS_DIR / "yolov8n.pt")
MODEL_CONFIDENCE = 0.50        # Minimum detection confidence (0.0–1.0)
MODEL_IOU_THRESHOLD = 0.45     # IoU threshold for NMS
MODEL_DEVICE = "cpu"           # "cpu" | "cuda" | "mps"
MAX_DETECTIONS = 10            # Max objects to detect per frame

# ── Camera Settings ────────────────────────────────────────────────────────────
CAMERA_INDEX = 0               # Webcam device index
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS = 30
SHOW_FULLSCREEN = True
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 800

# ── Tracker Settings (SORT) ────────────────────────────────────────────────────
TRACKER_MAX_AGE       = 30     # Frames to keep a lost track alive
TRACKER_MIN_HITS      = 3      # Frames before a track is confirmed
TRACKER_IOU_THRESHOLD = 0.30   # Min IoU to associate detection → track

# Pixels of centre movement to count as "moving" (not just jitter)
MOTION_THRESHOLD_PX = 12

# Pixels within which two objects are considered "near" each other
PROXIMITY_THRESHOLD_PX = 160   # ~25% of 640px frame width

# ── Scene Interpreter ──────────────────────────────────────────────────────────
MAX_SCENE_OBSERVATIONS = 3     # Max spoken observations per announcement

# ── Speech Throttling & State Memory ──────────────────────────────────────────
# Hard floor: never announce more often than this (seconds)
ANNOUNCEMENT_MIN_INTERVAL  = 2.5

# Keep-alive: announce current scene even if unchanged after this (seconds)
ANNOUNCEMENT_FORCED_INTERVAL = 15.0

# ── Audio / TTS Settings ───────────────────────────────────────────────────────
TTS_ENGINE = "pyttsx3"         # "pyttsx3" | "gtts"
TTS_RATE = 150                 # Words per minute (pyttsx3 only)
TTS_VOLUME = 1.0               # 0.0–1.0 (pyttsx3 only)
TTS_VOICE_GENDER = "female"    # "male" | "female" (pyttsx3 only)

# (Kept for backward compatibility — superseded by state-diff logic)
ANNOUNCEMENT_INTERVAL = 3.0

# Minimum number of frames an object must appear before announcing
MIN_DETECTION_FRAMES = 3

# ── Display Settings ───────────────────────────────────────────────────────────
SHOW_VIDEO_WINDOW = True       # Show live detection window
DRAW_BOUNDING_BOXES = True
DRAW_LABELS = True
WINDOW_TITLE = "VisionSpeak - Live Detection"

# ── Logging Settings ───────────────────────────────────────────────────────────
LOG_LEVEL = "INFO"             # DEBUG | INFO | WARNING | ERROR
LOG_TO_FILE = True
LOG_FILE = str(LOGS_DIR / "visionspeak.log")
LOG_MAX_BYTES = 5 * 1024 * 1024   # 5 MB
LOG_BACKUP_COUNT = 3

# ── Classes to Announce ────────────────────────────────────────────────────────
# Leave empty to announce all detected COCO classes.
# Example: ANNOUNCE_CLASSES = ["person", "car", "dog"]
ANNOUNCE_CLASSES = []

# COCO class names (YOLOv8 default)
COCO_CLASSES = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train",
    "truck", "boat", "traffic light", "fire hydrant", "stop sign",
    "parking meter", "bench", "bird", "cat", "dog", "horse", "sheep", "cow",
    "elephant", "bear", "zebra", "giraffe", "backpack", "umbrella", "handbag",
    "tie", "suitcase", "frisbee", "skis", "snowboard", "sports ball", "kite",
    "baseball bat", "baseball glove", "skateboard", "surfboard", "tennis racket",
    "bottle", "wine glass", "cup", "fork", "knife", "spoon", "bowl", "banana",
    "apple", "sandwich", "orange", "broccoli", "carrot", "hot dog", "pizza",
    "donut", "cake", "chair", "couch", "potted plant", "bed", "dining table",
    "toilet", "tv", "laptop", "mouse", "remote", "keyboard", "cell phone",
    "microwave", "oven", "toaster", "sink", "refrigerator", "book", "clock",
    "vase", "scissors", "teddy bear", "hair drier", "toothbrush",
]
