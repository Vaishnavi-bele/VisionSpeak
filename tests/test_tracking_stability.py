
from vision_system.object_tracking import SortTracker


def make_detection(x1, y1, x2, y2, class_id=16, class_name="dog"):
    return {
        "box": [x1, y1, x2, y2],
        "class_id": class_id,
        "class_name": class_name,
        "confidence": 0.95
    }


tracker = SortTracker(max_age=3, min_hits=1, iou_threshold=0.3)

frames = [
    [make_detection(100, 100, 200, 200),
     make_detection(400, 100, 500, 200)],

    [make_detection(110, 100, 210, 200),
     make_detection(390, 100, 490, 200)],

    [make_detection(120, 100, 220, 200),
     make_detection(380, 100, 480, 200)],

    [make_detection(130, 100, 230, 200),
     make_detection(370, 100, 470, 200)],

    [make_detection(140, 100, 240, 200),
     make_detection(360, 100, 460, 200)],
]

previous_ids = None

for frame_number, detections in enumerate(frames, start=1):
    tracks = tracker.update(detections)
    current_ids = sorted(track.track_id for track in tracks)

    print(f"Frame {frame_number}: IDs = {current_ids}")

    if frame_number == 1:
        previous_ids = current_ids
    else:
        assert current_ids == previous_ids, (
            f"Track IDs changed! Previous: {previous_ids}, "
            f"Current: {current_ids}"
        )

print("\nPASS: Both objects maintained stable track IDs.")
