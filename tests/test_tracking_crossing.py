from vision_system.object_tracking import SortTracker

def make_detection(x1, y1, x2, y2):
    return {
        "box": [x1, y1, x2, y2],
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.95
    }


def test_tracker_handles_crossing_objects():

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
            make_detection(150, 100, 250, 200),
            make_detection(350, 100, 450, 200)
        ],
        [
            make_detection(200, 100, 300, 200),
            make_detection(300, 100, 400, 200)
        ],
        [
            make_detection(250, 100, 350, 200),
            make_detection(250, 100, 350, 200)
        ],
        [
            make_detection(300, 100, 400, 200),
            make_detection(200, 100, 300, 200)
        ]
    ]

    for frame_number, detections in enumerate(frames, start=1):

        tracks = tracker.update(detections)

        print(
            f"Frame {frame_number}: "
            f"Active tracks = {[t.track_id for t in tracks]}"
        )

        assert len(tracks) >= 1, (
            f"No active tracks at frame {frame_number}"
        )

        for track in tracks:
            assert track.track_id > 0
            assert track.class_name == "dog"
            assert len(track.box) == 4

    print("\nPASS: Tracker processed the crossing scenario.")
