
from vision_system.object_tracking import SortTracker


def detection(box):
    return {
        "box": box,
        "class_id": 39,
        "class_name": "bottle",
        "confidence": 0.95
    }


tracker = SortTracker(max_age=5, min_hits=1, iou_threshold=0.3)

frames = [
    [detection([100, 100, 200, 300])],

    # Two overlapping detections for one physical bottle
    [
        detection([102, 102, 202, 302]),
        detection([105, 105, 205, 305])
    ],

    [detection([110, 100, 210, 300])]
]

for frame_number, detections in enumerate(frames, start=1):
    tracks = tracker.update(detections)

    print(f"\nFrame {frame_number}")
    print("Detection count:", len(detections))
    print("Active track count:", len(tracker.tracks))

    for track in tracks:
        print(
            f"Track ID: {track.track_id}, "
            f"Box: {track.box}"
        )
