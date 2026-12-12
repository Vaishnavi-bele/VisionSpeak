import cv2
import time

from vision_system.camera import Camera
from vision_system.object_detection import ObjectDetector
from vision_system.object_tracking import SortTracker


camera = Camera()

detector = ObjectDetector(
    model_path="yolov8n.pt",
    confidence=0.35,
    device="cpu",
    imgsz=320
)

tracker = SortTracker(
    max_age=30,
    min_hits=2,
    iou_threshold=0.3
)

frame_count = 0

camera_time = 0
detection_time = 0
tracking_time = 0
display_time = 0
total_time = 0


frame_count = 0
detection_interval = 1

try:
    camera.start()

    print("VisionSpeak optimized tracking started.")
    print("Detection interval:", detection_interval)
    print("Press Q or ESC to exit.")

    while True:

        start_time = time.perf_counter()

        frame = camera.read_frame()

        # Run YOLO on every second frame
        if frame_count % detection_interval == 0:

            detections = detector.detect(frame)

            tracks = tracker.update(detections)

        else:

            # Predict object positions without YOLO
            tracks = tracker.predict_only()

        frame_count += 1

        # Draw tracked objects
        for track in tracks:

            x1, y1, x2, y2 = map(int, track.box)

            label = f"{track.class_name} ID: {track.track_id}"

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                label,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        elapsed = time.perf_counter() - start_time
        fps = 1 / elapsed if elapsed > 0 else 0

        cv2.putText(
            frame,
            f"FPS: {fps:.2f}",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.imshow("VisionSpeak - Optimized Tracking", frame)

        key = cv2.waitKey(10) & 0xFF

        if key == ord("q") or key == ord("Q") or key == 27:
            break

finally:
    camera.stop()
    cv2.destroyAllWindows()
    print("VisionSpeak tracking stopped.")
