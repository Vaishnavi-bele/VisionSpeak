
import base64
import binascii
import asyncio
import threading

from contextlib import asynccontextmanager
from pathlib import Path

import cv2
import numpy as np
import edge_tts

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, StreamingResponse
from pydantic import BaseModel, Field

from vision_system.object_detection import ObjectDetector
from ai_intelligence.knowledge_base import KnowledgeBase


# =============================================
# PROJECT PATHS
# =============================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "yolov8n.pt"


# =============================================
# APPLICATION STATE
# =============================================

detector = None
knowledge_base = None

VOICE_NAME = "en-US-AvaNeural"

# Prevent simultaneous inference calls on the same YOLO model.
detection_lock = threading.Lock()


# =============================================
# REQUEST MODELS
# =============================================

class DetectionRequest(BaseModel):

    image: str = Field(
        ...,
        description="Base64 encoded webcam image"
    )


# =============================================
# SHORT CAMERA LABEL
# =============================================

def create_short_label(name, information):

    return name.title()


# =============================================
# APPLICATION LIFECYCLE
# =============================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    global detector, knowledge_base

    print("[VISION SPEAK] Loading AI model...")

    if not MODEL_PATH.exists():

        raise RuntimeError(
            f"YOLO model not found: {MODEL_PATH}"
        )

    detector = ObjectDetector(
        model_path=str(MODEL_PATH),
        confidence=0.70,
        device="0",
        imgsz=416,
        nms_iou=0.45,
        max_det=50
    )

    knowledge_base = KnowledgeBase()

    print("[VISION SPEAK] Backend initialized.")

    yield

    detector = None
    knowledge_base = None

    print("[VISION SPEAK] Backend stopped.")


# =============================================
# FASTAPI APPLICATION
# =============================================

app = FastAPI(
    title="VisionSpeak API",
    description=(
        "AI-powered object detection, "
        "educational explanations and natural voice narration."
    ),
    version="1.2.0",
    lifespan=lifespan
)


# =============================================
# CORS
# =============================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5501",
        "http://127.0.0.1:5501",
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# =============================================
# HEALTH CHECK
# =============================================

@app.get("/api/health")
def health_check():

    return {
        "status": "healthy",
        "application": "VisionSpeak",
        "model_loaded": detector is not None,
        "knowledge_base_loaded": knowledge_base is not None,
        "voice": VOICE_NAME
    }


# =============================================
# YOLO INFERENCE
# =============================================

def run_yolo_inference(frame):

    with detection_lock:

        return detector.detect(frame)


# =============================================
# OBJECT DETECTION
# =============================================

@app.post("/api/detect")
async def detect_objects(request: DetectionRequest):

    if detector is None or knowledge_base is None:

        raise HTTPException(
            status_code=503,
            detail="AI services are not initialized."
        )

    try:

        # Decode incoming image.
        image_data = request.image

        if "," in image_data:

            image_data = image_data.split(",", 1)[1]

        decoded_image = base64.b64decode(
            image_data,
            validate=True
        )

        image_array = np.frombuffer(
            decoded_image,
            dtype=np.uint8
        )

        frame = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
        )

        if frame is None:

            raise HTTPException(
                status_code=400,
                detail="Invalid image received."
            )

        # Run YOLO outside the FastAPI event loop.
        detections = await asyncio.to_thread(
            run_yolo_inference,
            frame
        )

        objects = []

        for detection in detections:

            name = detection["class_name"]

            information = knowledge_base.get_explanation(name)

            short_label = create_short_label(
                name,
                information
            )

            x1, y1, x2, y2 = detection["box"]

            objects.append({

                "name": information["name"],

                "category": information["category"],

                "confidence": round(
                    float(detection["confidence"]), 3
                ),

                # Keep box format as an object.
                # This matches the current frontend.
                "box": {
                    "x1": round(float(x1), 2),
                    "y1": round(float(y1), 2),
                    "x2": round(float(x2), 2),
                    "y2": round(float(y2), 2)
                },

                "short_label": short_label,

                "description": information["description"],

                "short_description": information["short_description"],

                "purpose": information["purpose"],

                "fun_fact": information["fun_fact"],

                "found": information["found"]

            })

        return {

            "success": True,

            "image_width": int(frame.shape[1]),

            "image_height": int(frame.shape[0]),

            "object_count": len(objects),

            "objects": objects

        }

    except HTTPException:

        raise

    except (binascii.Error, ValueError):

        raise HTTPException(
            status_code=400,
            detail="Invalid base64 image data."
        )

    except Exception as error:

        print(f"[DETECTION ERROR] {error}")

        raise HTTPException(
            status_code=500,
            detail="Object detection failed."
        )


# =============================================
# WELCOME GREETING
# =============================================

@app.get("/api/greeting")
async def generate_greeting():

    greeting_text = (
        "Hello, Explorer! Welcome to VisionSpeak. "
        "I'm so excited to explore the world with you. "
        "Are you ready to discover something amazing? "
        "Let's begin!"
    )

    async def audio_stream():

        communicator = edge_tts.Communicate(
            text=greeting_text,
            voice=VOICE_NAME,
            rate="+8%",
            volume="+0%",
            pitch="+15Hz"
        )

        async for chunk in communicator.stream():

            if chunk["type"] == "audio":

                yield chunk["data"]

    return StreamingResponse(
        audio_stream(),
        media_type="audio/mpeg",
        headers={
            "Content-Disposition": (
                "inline; filename=visionspeak-greeting.mp3"
            ),
            "Cache-Control": "no-store"
        }
    )


# =============================================
# STREAMING EDUCATIONAL SPEECH
# =============================================

@app.get("/api/speak")
async def speak_explanation(
    text: str = Query(
        ...,
        min_length=1,
        max_length=5000
    )
):

    text = text.strip()

    if not text:

        raise HTTPException(
            status_code=400,
            detail="Speech text cannot be empty."
        )

    async def audio_stream():

        communicator = edge_tts.Communicate(
            text=text,
            voice=VOICE_NAME,
            rate="-3%",
            volume="+0%",
            pitch="+5Hz"
        )

        async for chunk in communicator.stream():

            if chunk["type"] == "audio":

                yield chunk["data"]

    return StreamingResponse(
        audio_stream(),
        media_type="audio/mpeg",
        headers={
            "Cache-Control": "no-store",
            "X-Accel-Buffering": "no"
        }
    )
