from ultralytics import YOLO
class ObjectDetector:

    def __init__(
        self,
        model_path="yolov8n.pt",
        confidence=0.25,
        device="cpu",
        imgsz=416,
        nms_iou=0.45,
        max_det=100
    ):
        self.confidence = confidence
        self.device = device
        self.imgsz = imgsz
        self.nms_iou = nms_iou
        self.max_det = max_det

        self.model = YOLO(model_path)

        print("Object detection system initialized.")
        print(f"Device: {self.device}")
        print(f"Confidence threshold: {self.confidence}")
        print(f"NMS IoU threshold: {self.nms_iou}")

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            conf=self.confidence,
            iou=self.nms_iou,
            device=self.device,
            imgsz=self.imgsz,
            max_det=self.max_det,
            verbose=False
        )

        result = results[0]
        detections = []

        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0].item())
                class_name = self.model.names[class_id]

                confidence = float(box.conf[0].item())
                coordinates = box.xyxy[0].tolist()

                detections.append({
                    "class_id": class_id,
                    "class_name": class_name,
                    "confidence": confidence,
                    "box": coordinates
                })

        return detections
