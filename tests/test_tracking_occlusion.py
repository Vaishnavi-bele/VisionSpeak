from vision_system.object_tracking import SortTracker

def make_detection(x1, y1, x2, y2):
    return {
        "box": [x1, y1, x2, y2],
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.95
    }

def test_tracker_recovers_after_temporary_occlusion():

    tracker = SortTracker(
        max_age=5,
        min_hits=1,
        iou_threshold=0.3
    )

    # Frame 1: Dog appears.
    tracks = tracker.update([
        make_detection(100, 100, 200, 200)
    ])

    assert len(tracks) == 1
    original_id = tracks[0].track_id

    # Frame 2: Dog moves.
    tracks = tracker.update([
        make_detection(110, 100, 210, 200)
    ])

    assert tracks[0].track_id == original_id

    # Frames 3 and 4: Dog temporarily disappears.
    tracker.update([])
    tracker.update([])

    assert any(
        track.track_id == original_id
        for track in tracker.tracks
    )

    # Frame 5: Dog returns.
    tracks = tracker.update([
        make_detection(140, 100, 240, 200)
    ])

    assert len(tracks) == 1
    assert tracks[0].track_id == original_id

    print("\nPASS: Original tracking ID recovered after occlusion.")
