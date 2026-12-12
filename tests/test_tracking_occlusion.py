
from vision_system.object_tracking import SortTracker


def detection(x1, y1, x2, y2):
    return {
        "box": [x1, y1, x2, y2],
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.95
    }


tracker = SortTracker(max_age=5, min_hits=1, iou_threshold=0.3)

frames = [
    [detection(100, 100, 200, 200)],
    [detection(110, 100, 210, 200)],
    [],  # Object disappears
    [],  # Still missing
    [detection(140, 100, 240, 200)],  # Object returns
]

original_id = None

for frame_number, detections in enumerate(frames, start=1):
    tracks = tracker.update(detections)

    ids = [track.track_id for track in tracks]

    print(f"Frame {frame_number}: IDs = {ids}")

    if frame_number == 2:
        original_id = ids[0]

    if frame_number == 5:
        assert original_id in ids, (
            f"Object received a new ID! Original: {original_id}, "
            f"Current: {ids}"
        )

print("\nPASS: Object retained its ID after temporary disappearance.")
