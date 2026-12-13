from vision_system.object_tracking import SortTracker

def make_detection(x1, y1, x2, y2, class_id=16, class_name="dog"):
    return {
        "box": [x1, y1, x2, y2],
        "class_id": class_id,
        "class_name": class_name,
        "confidence": 0.95
    }

def test_tracking_ids_remain_stable():

    tracker = SortTracker(
        max_age=3,
        min_hits=1,
        iou_threshold=0.3
    )

    frames = [
        [
            make_detection(100, 100, 200, 200),
            make_detection(400, 100, 500, 200)
        ],
        [
            make_detection(110, 100, 210, 200),
            make_detection(390, 100, 490, 200)
        ],
        [
            make_detection(120, 100, 220, 200),
            make_detection(380, 100, 480, 200)
        ],
        [
            make_detection(130, 100, 230, 200),
            make_detection(370, 100, 470, 200)
        ],
        [
            make_detection(140, 100, 240, 200),
            make_detection(360, 100, 460, 200)
        ],
    ]

    original_ids = None

    for frame_number, detections in enumerate(frames, start=1):

        tracks = tracker.update(detections)

        assert len(tracks) == 2, (
            f"Expected 2 tracks at frame {frame_number}"
        )

        # Sort by horizontal position to identify each object.
        tracks.sort(
            key=lambda track: (track.box[0] + track.box[2]) / 2
        )

        current_ids = [
            track.track_id for track in tracks
        ]

        print(f"Frame {frame_number}: IDs = {current_ids}")

        if original_ids is None:
            original_ids = current_ids

        assert current_ids == original_ids, (
            f"Track IDs changed at frame {frame_number}: "
            f"Expected {original_ids}, got {current_ids}"
        )

    assert len(tracker.tracks) == 2

    print("\nPASS: Both objects maintained stable track IDs.")
