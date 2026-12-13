import pytest

from vision_system import object_detection
class FakeScalar:
    def __init__(self, value):
        self.value = value

    def item(self):
        return self.value


class FakeCoordinates:
    def __init__(self, values):
        self.values = values

    def tolist(self):
        return self.values


class FakeBox:
    def __init__(self, class_id, confidence, coordinates):
        self.cls = [FakeScalar(class_id)]
        self.conf = [FakeScalar(confidence)]
        self.xyxy = [FakeCoordinates(coordinates)]


class FakeResult:
    def __init__(self, boxes):
        self.boxes = boxes


class FakeYOLO:
    def __init__(self, model_path):
        self.model_path = model_path
        self.names = {
            0: "person",
            39: "bottle",
            56: "chair"
        }
        self.prediction_args = None

    def predict(self, **kwargs):
        self.prediction_args = kwargs

        return [
            FakeResult([
                FakeBox(0, 0.95, [50.0, 60.0, 200.0, 300.0]),
                FakeBox(39, 0.87, [250.0, 100.0, 320.0, 280.0])
            ])
        ]


@pytest.fixture
def detector(monkeypatch):
    monkeypatch.setattr(
        object_detection,
        "YOLO",
        FakeYOLO
    )

    return object_detection.ObjectDetector()


def test_detector_initialization(detector):
    assert detector.confidence == 0.25
    assert detector.device == "cpu"
    assert detector.imgsz == 416
    assert detector.nms_iou == 0.45
    assert detector.max_det == 100


def test_custom_detector_configuration(monkeypatch):
    monkeypatch.setattr(
        object_detection,
        "YOLO",
        FakeYOLO
    )

    detector = object_detection.ObjectDetector(
        model_path="custom.pt",
        confidence=0.35,
        device="0",
        imgsz=320,
        nms_iou=0.50,
        max_det=50
    )

    assert detector.confidence == 0.35
    assert detector.device == "0"
    assert detector.imgsz == 320
    assert detector.nms_iou == 0.50
    assert detector.max_det == 50
    assert detector.model.model_path == "custom.pt"


def test_detect_returns_expected_objects(detector):
    image = object()

    detections = detector.detect(image)

    assert len(detections) == 2

    assert detections[0] == {
        "class_id": 0,
        "class_name": "person",
        "confidence": 0.95,
        "box": [50.0, 60.0, 200.0, 300.0]
    }

    assert detections[1] == {
        "class_id": 39,
        "class_name": "bottle",
        "confidence": 0.87,
        "box": [250.0, 100.0, 320.0, 280.0]
    }


def test_prediction_receives_correct_configuration(detector):
    image = object()

    detector.detect(image)

    args = detector.model.prediction_args

    assert args["source"] is image
    assert args["conf"] == 0.25
    assert args["iou"] == 0.45
    assert args["device"] == "cpu"
    assert args["imgsz"] == 416
    assert args["max_det"] == 100
    assert args["verbose"] is False


def test_empty_detection_results(detector):
    detector.model.predict = lambda **kwargs: [
        FakeResult([])
    ]

    detections = detector.detect(object())

    assert detections == []


def test_none_boxes_returns_empty_list(detector):
    detector.model.predict = lambda **kwargs: [
        FakeResult(None)
    ]

    detections = detector.detect(object())

    assert detections == []


def test_class_name_is_resolved_from_model(detector):
    detections = detector.detect(object())

    assert detections[0]["class_name"] == "person"
    assert detections[1]["class_name"] == "bottle"


def test_detection_confidence_is_float(detector):
    detections = detector.detect(object())

    for detection in detections:
        assert isinstance(detection["confidence"], float)
        assert 0.0 <= detection["confidence"] <= 1.0
