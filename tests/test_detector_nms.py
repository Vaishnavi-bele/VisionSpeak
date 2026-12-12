
import cv2

from vision_system.object_detection import ObjectDetector


detector = ObjectDetector(
    model_path="yolov8n.pt",
    confidence=0.25,
    device="0",
    imgsz=416,
    nms_iou=0.45
)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("Camera could not be opened.")

try:
    for frame_number in range(100):

        success, frame = camera.read()

        if not success:
            print("Frame could not be captured.")
            break

        detections = detector.detect(frame)

        for detection in detections:

            x1, y1, x2, y2 = map(int, detection["box"])

            label = (
                f'{detection["class_name"]} '
                f'{detection["confidence"]:.2f}'
            )

            # Draw bounding box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # Draw object label
            cv2.putText(
                frame,
                label,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        cv2.imshow("YOLO Detection - Bounding Boxes", frame)

        print(f"\nFrame {frame_number + 1}")
        print("Detection count:", len(detections))

        for detection in detections:
            print(
                detection["class_name"],
                round(detection["confidence"], 3),
                detection["box"]
            )

        cv2.imshow("YOLO NMS Test", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
