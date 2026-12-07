
from ultralytics import YOLO


class ObjectDetector:

    def __init__(
        self,
        model_path="yolov8n.pt",
        confidence=0.25,
        device="cpu"
    ):
        # Store configuration
        self.confidence = confidence
        self.device = device

        # Load pretrained YOLO model
        self.model = YOLO(model_path)

        print("Object detection system initialized.")

    def detect(self, frame):

        # Run object detection
        results = self.model.predict(
            source=frame,
            conf=self.confidence,
            device=self.device,
            verbose=False
        )

        # Get results for the image
        result = results[0]

        detections = []

        # Extract individual detections
        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0].item())

                class_name = self.model.names[class_id]

                confidence = float(box.conf[0].item())

                coordinates = [
                        round(value, 2)
                        for value in box.xyxy[0].tolist()
                    ]

                detection = {
                    "class_id": class_id,
                    "class_name": class_name,
                    "confidence": confidence,
                    "box": coordinates
                }

                detections.append(detection)

        return detections
