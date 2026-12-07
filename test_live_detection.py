import cv2

from vision_system.camera import Camera
from vision_system.object_detection import ObjectDetector

def main():

    camera = Camera()
    detector = ObjectDetector()

    try:

        # Initialize camera
        camera.start()

        print("Live object detection started.")
        print("Press Q to exit.")

        # Process camera frames
        for frame in camera.get_frames():

            # Detect objects
            detections = detector.detect(frame)

            # Draw bounding boxes
            for detection in detections:

                x1, y1, x2, y2 = map(
                    int,
                    detection["box"]
                )

                label = (
                    f'{detection["class_name"]} '
                    f'{detection["confidence"]:.2f}'
                )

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

            # Display output
            cv2.imshow(
                "VisionSpeak - Live Object Detection",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except Exception as error:

        print("Detection error:", error)

    finally:

        camera.stop()
        cv2.destroyAllWindows()

        print("Live detection stopped.")


if __name__ == "__main__":
    main()
