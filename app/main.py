"""
VisionSpeak Main  (v2 — Tracking + Scene Intelligence + State-Diff Throttling)
────────────────────────────────────────────────────────────────────────────────
Pipeline per frame:
  Frame → YOLO Detector → SORT Tracker → Scene Interpreter → State Manager
                                                                     ↓
                                                           Speak only on change
"""

import time
import signal
import sys

from app.utils.logger import get_logger
from app.utils.helpers import ensure_dirs, download_model_if_missing
from app.vision.camera import Camera
from app.vision.detector import Detector
from app.vision.tracker import SORTTracker
from app.vision.scene_interpreter import SceneInterpreter
from app.vision.scene_state import SceneStateManager
from app.audio.speaker import Speaker
from app import config

logger = get_logger(__name__)


def _build_shutdown_handler(camera: Camera, speaker: Speaker):
    def handler(signum, frame):
        logger.info("Shutdown signal received. Cleaning up...")
        camera.release()
        speaker.stop()
        sys.exit(0)
    return handler


def main():
    logger.info("=" * 60)
    logger.info("  VisionSpeak v2 — Tracking + Scene Intelligence")
    logger.info("=" * 60)

    # ── Initialise all components ──────────────────────────────────────────────
    ensure_dirs()
    download_model_if_missing(config.MODEL_PATH)

    camera      = Camera()
    detector    = Detector()
    tracker     = SORTTracker()
    interpreter = SceneInterpreter()
    state_mgr   = SceneStateManager()
    speaker     = Speaker()

    shutdown = _build_shutdown_handler(camera, speaker)
    signal.signal(signal.SIGINT,  shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    if not camera.open():
        logger.error("Failed to open camera. Exiting.")
        sys.exit(1)

    logger.info("Camera ready. Pipeline running. Press 'q' or Ctrl+C to quit.")

    # ── Main loop ──────────────────────────────────────────────────────────────
    try:
        while True:
            # 1. Capture frame
            frame = camera.read_frame()
            if frame is None:
                logger.warning("Empty frame — skipping.")
                continue

            # 2. YOLO detection
            detections = detector.detect(frame)

            # 3. SORT tracking  →  List[TrackedObject]
            tracked = tracker.update(detections)

            # 4. Scene interpretation  →  List[str] observations
            observations = interpreter.interpret(tracked)

            # 5. State-diff throttling  →  speak only on meaningful change
            should_speak, reason = state_mgr.should_announce(observations, tracked)
            if should_speak:
                sentence = interpreter.to_sentence(observations)
                if sentence:
                    logger.info("[%s] -> %s", reason, sentence)
                    speaker.speak(sentence)
                    state_mgr.commit(observations, tracked)
                else:
                    state_mgr.commit([], tracked)

            # 6. Annotate and display
            if config.SHOW_VIDEO_WINDOW:
                annotated = detector.annotate_tracked(frame, tracked)
                _draw_hud(annotated, observations, state_mgr)
                camera.show_frame(annotated, title=config.WINDOW_TITLE)

            # 7. Quit check
            if camera.should_quit():
                logger.info("User quit.")
                break

    except Exception as exc:
        logger.exception("Unexpected error: %s", exc)

    finally:
        camera.release()
        speaker.stop()
        logger.info("VisionSpeak stopped.")


# ── HUD overlay ───────────────────────────────────────────────────────────────

def _draw_hud(frame, observations, state_mgr: SceneStateManager) -> None:
    """Draw a semi-transparent HUD showing current scene observations."""
    import cv2

    h, w = frame.shape[:2]
    hud_h = min(20 + len(observations) * 22, h // 3)

    overlay = frame.copy()
    cv2.rectangle(overlay, (0, h - hud_h), (w, h), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.45, frame, 0.55, 0, frame)

    y = h - hud_h + 18
    for obs in observations:
        cv2.putText(frame, f"* {obs}", (8, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 180), 1, cv2.LINE_AA)
        y += 22

    elapsed = state_mgr.seconds_since_last_announce
    status = f"Last spoke: {elapsed:.1f}s ago"
    cv2.putText(frame, status, (8, 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.42, (200, 200, 200), 1, cv2.LINE_AA)


if __name__ == "__main__":
    main()
