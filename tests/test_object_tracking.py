import numpy as np
import pytest

from vision_system.object_tracking import (
    convert_bbox_to_state,
    convert_state_to_bbox,
    KalmanFilter,
    Track,
    calculate_iou,
    match_detections,
    SortTracker
)

def make_detection(box, class_id=16, class_name="dog"):
    return {
        "box": box,
        "class_id": class_id,
        "class_name": class_name,
        "confidence": 0.95
    }


def test_bbox_to_state():
    box = [100, 120, 200, 300]

    state = convert_bbox_to_state(box)

    assert state[0] == 150
    assert state[1] == 210
    assert state[2] == 18000
    assert pytest.approx(state[3]) == 100 / 180


def test_invalid_bbox_length():
    with pytest.raises(ValueError):
        convert_bbox_to_state([100, 100, 200])


@pytest.mark.parametrize(
    "box",
    [
        [100, 100, 100, 200],
        [100, 100, 200, 100],
        [200, 100, 100, 200]
    ]
)
def test_invalid_bbox_dimensions(box):
    with pytest.raises(ValueError):
        convert_bbox_to_state(box)


def test_state_to_bbox():
    original_box = [100, 120, 200, 300]

    state = convert_bbox_to_state(original_box)
    reconstructed = convert_state_to_bbox(state)

    assert np.allclose(reconstructed, original_box)


def test_invalid_state_to_bbox():
    with pytest.raises(ValueError):
        convert_state_to_bbox([150, 150, -100, 1])


def test_kalman_filter_prediction():
    initial_state = [150, 150, 10000, 1, 10, 5, 0]

    kalman = KalmanFilter(initial_state)

    predicted = kalman.predict()

    assert predicted[0] == 160
    assert predicted[1] == 155


def test_kalman_filter_update():
    initial_state = [150, 150, 10000, 1, 0, 0, 0]

    kalman = KalmanFilter(initial_state)

    measurement = [160, 150, 10000, 1]

    updated = kalman.update(measurement)

    assert updated[0] > 150
    assert updated[0] < 160


def test_identical_boxes_iou():
    box = [100, 100, 200, 200]

    assert calculate_iou(box, box) == pytest.approx(1.0)


def test_partial_overlap_iou():
    box_a = [100, 100, 200, 200]
    box_b = [150, 150, 250, 250]

    assert calculate_iou(box_a, box_b) == pytest.approx(1 / 7)


def test_no_overlap_iou():
    box_a = [100, 100, 200, 200]
    box_b = [300, 300, 400, 400]

    assert calculate_iou(box_a, box_b) == 0.0


def test_hungarian_matching():
    iou_matrix = np.array([
        [0.9, 0.2],
        [0.3, 0.85]
    ])

    matches, unmatched_tracks, unmatched_detections = (
        match_detections(iou_matrix, threshold=0.3)
    )

    assert set(matches) == {(0, 0), (1, 1)}
    assert unmatched_tracks == []
    assert unmatched_detections == []


def test_unmatched_detections():
    iou_matrix = np.array([
        [0.9, 0.1],
        [0.15, 0.2]
    ])

    matches, unmatched_tracks, unmatched_detections = (
        match_detections(iou_matrix, threshold=0.3)
    )

    assert matches == [(0, 0)]
    assert unmatched_tracks == [1]
    assert unmatched_detections == [1]


def test_track_lifecycle():
    track = Track(
        track_id=1,
        box=[100, 100, 200, 200],
        class_id=16,
        class_name="dog"
    )

    assert track.track_id == 1
    assert track.hits == 1
    assert track.hit_streak == 1
    assert track.age == 1
    assert track.time_since_update == 0

    track.predict()

    assert track.age == 2
    assert track.time_since_update == 1

    track.update([110, 100, 210, 200])

    assert track.hits == 2
    assert track.hit_streak == 2
    assert track.time_since_update == 0


def test_tracker_initialization():
    tracker = SortTracker(
        max_age=5,
        min_hits=2,
        iou_threshold=0.3
    )

    assert tracker.max_age == 5
    assert tracker.min_hits == 2
    assert tracker.iou_threshold == 0.3
    assert tracker.tracks == []
    assert tracker.next_id == 1


def test_tracker_creates_new_track():
    tracker = SortTracker(
        max_age=5,
        min_hits=1
    )

    tracks = tracker.update([
        make_detection([100, 100, 200, 200])
    ])

    assert len(tracks) == 1
    assert tracks[0].track_id == 1
    assert tracks[0].class_name == "dog"


def test_tracker_preserves_ids_during_motion():
    tracker = SortTracker(
        max_age=5,
        min_hits=1,
        iou_threshold=0.3
    )

    frames = [
        [
            make_detection([100, 100, 200, 200]),
            make_detection([400, 100, 500, 200])
        ],
        [
            make_detection([110, 100, 210, 200]),
            make_detection([390, 100, 490, 200])
        ],
        [
            make_detection([120, 100, 220, 200]),
            make_detection([380, 100, 480, 200])
        ]
    ]

    original_ids = None

    for detections in frames:
        tracks = tracker.update(detections)

        current_ids = sorted(
            track.track_id for track in tracks
        )

        if original_ids is None:
            original_ids = current_ids

        assert current_ids == original_ids


def test_tracker_removes_expired_tracks():
    tracker = SortTracker(
        max_age=2,
        min_hits=1
    )

    tracker.update([
        make_detection([100, 100, 200, 200])
    ])

    assert len(tracker.tracks) == 1

    tracker.update([])
    tracker.update([])

    assert len(tracker.tracks) == 1

    tracker.update([])

    assert len(tracker.tracks) == 0


def test_prediction_only():
    tracker = SortTracker(
        max_age=5,
        min_hits=1,
        iou_threshold=0.3
    )

    tracks = tracker.update([
        make_detection([100, 100, 200, 200])
    ])

    original_id = tracks[0].track_id

    predicted_tracks = tracker.predict_only()

    assert len(predicted_tracks) == 1
    assert predicted_tracks[0].track_id == original_id
    assert predicted_tracks[0].time_since_update == 1


def test_class_aware_association():
    tracker = SortTracker(
        max_age=5,
        min_hits=1,
        iou_threshold=0.3
    )

    tracker.update([
        make_detection(
            [100, 100, 200, 200],
            class_id=16,
            class_name="dog"
        )
    ])

    tracks = tracker.update([
        make_detection(
            [100, 100, 200, 200],
            class_id=0,
            class_name="person"
        )
    ])

    # Different classes cannot match the existing track.
    assert len(tracks) == 1
    assert tracks[0].track_id == 2
    assert tracks[0].class_name == "person"
    assert len(tracker.tracks) == 2
