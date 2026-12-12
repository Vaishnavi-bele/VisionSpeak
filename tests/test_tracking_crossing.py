
from vision_system.object_tracking import SortTracker


def detection(x1, x2):
    return {
        "box": [x1, 100, x2, 200],
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.95
    }


tracker = SortTracker(max_age=5, min_hits=1, iou_threshold=0.3)

frames = [
    [detection(100, 200), detection(300, 400)],
    [detection(130, 230), detection(270, 370)],
    [detection(160, 260), detection(240, 340)],
    [detection(190, 290), detection(210, 310)],
    [detection(220, 320), detection(180, 280)],
]

for frame_number, detections in enumerate(frames, start=1):
    tracks = tracker.update(detections)

    print(f"\nFrame {frame_number}")

    for track in tracks:
        center_x = (track.box[0] + track.box[2]) / 2
        print(f"ID: {track.track_id}, Center X: {center_x:.1f}")

print("\nCrossing-object test completed.")
