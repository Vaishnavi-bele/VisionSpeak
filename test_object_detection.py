import cv2
from vision_system.object_detection import ObjectDetector

def main():

    # Initialize detector
    detector = ObjectDetector()

    # Load sample image
    image = cv2.imread("bus.jpg")

    if image is None:
        raise RuntimeError("Could not load bus.jpg")

    # Detect objects
    detections = detector.detect(image)

    # Display results
    print("\nObjects detected:", len(detections))

    for detection in detections:

        print("\nObject:", detection["class_name"])
        print("Class ID:", detection["class_id"])
        print("Confidence:", round(detection["confidence"], 3))
        print("Bounding box:", detection["box"])


if __name__ == "__main__":
    main()
