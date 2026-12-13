from vision_system.object_tracking import SortTracker

def make_detection(box):
    return {
        "box": box,
        "class_id": 39,
        "class_name": "bottle",
        "confidence": 0.95
    }

def test_tracker_behavior_with_duplicate_detections():

    tracker = SortTracker(
        max_age=5,
        min_hits=1,
        iou_threshold=0.3
    )

    # Frame 1: One bottle.
    tracks = tracker.update([
        make_detection([100, 100, 200, 300])
    ])

    assert len(tracks) == 1

    original_id = tracks[0].track_id

    # Frame 2: Two highly overlapping detections
    # representing the same bottle.
    detections = [
        make_detection([102, 100, 202, 300]),
        make_detection([105, 102, 205, 302])
    ]

    tracks = tracker.update(detections)

    print("Original ID:", original_id)
    print("Active track IDs:", [t.track_id for t in tracks])
    print("Total internal tracks:", len(tracker.tracks))

    # This test documents the current SORT limitation:
    # an unmatched duplicate detection creates another track.
    assert len(tracker.tracks) == 2

    assert original_id in [
        track.track_id for track in tracker.tracks
    ]

    print("\nCurrent behavior confirmed: duplicate detection can create an extra track.")
