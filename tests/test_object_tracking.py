
import numpy as np

from vision_system.object_tracking import (
    convert_bbox_to_state,
    convert_state_to_bbox,
    KalmanFilter,
    Track,
    calculate_iou,
    match_detections,
    SortTracker
)


# ==========================================
# TEST 1: BOUNDING BOX TO STATE
# ==========================================

print("\nTEST 1: Bounding Box to State")

box = [100, 120, 200, 300]

state = convert_bbox_to_state(box)

print("Original box:", box)
print("Converted state:", state)


# ==========================================
# TEST 2: KALMAN FILTER
# ==========================================

print("\nTEST 2: Kalman Filter")

initial_state = state + [20, 5, 0]

kalman = KalmanFilter(initial_state)

predicted_state = kalman.predict()

print("Predicted state:")
print(predicted_state)

measurement = convert_bbox_to_state(
    [125, 125, 225, 305]
)

updated_state = kalman.update(measurement)

print("Updated state:")
print(updated_state)


# ==========================================
# TEST 3: IOU
# ==========================================

print("\nTEST 3: IoU")

box_a = [100, 100, 200, 200]
box_b = [100, 100, 200, 200]
box_c = [150, 150, 250, 250]
box_d = [300, 300, 400, 400]

print("Identical IoU:", calculate_iou(box_a, box_b))
print("Partial IoU:", calculate_iou(box_a, box_c))
print("No overlap IoU:", calculate_iou(box_a, box_d))


# ==========================================
# TEST 4: HUNGARIAN MATCHING
# ==========================================

print("\nTEST 4: Hungarian Matching")

iou_matrix = np.array([
    [0.9, 0.2],
    [0.3, 0.85]
])

matches, unmatched_tracks, unmatched_detections = (
    match_detections(iou_matrix, threshold=0.3)
)

print("Matches:", matches)
print("Unmatched tracks:", unmatched_tracks)
print("Unmatched detections:", unmatched_detections)


# ==========================================
# TEST 5: UNMATCHED OBJECTS
# ==========================================

print("\nTEST 5: Unmatched Objects")

iou_matrix = np.array([
    [0.9, 0.1],
    [0.15, 0.2]
])

matches, unmatched_tracks, unmatched_detections = (
    match_detections(iou_matrix, threshold=0.3)
)

print("Matches:", matches)
print("Unmatched tracks:", unmatched_tracks)
print("Unmatched detections:", unmatched_detections)


# ==========================================
# TEST 6: TRACK CLASS
# ==========================================

print("\nTEST 6: Track Class")

track = Track(
    track_id=1,
    box=[100, 100, 200, 200],
    class_id=16,
    class_name="dog"
)

print("Initial track ID:", track.track_id)
print("Class:", track.class_name)
print("Hits:", track.hits)
print("Hit streak:", track.hit_streak)
print("Age:", track.age)
print("Missed frames:", track.time_since_update)

track.predict()

print("\nAfter prediction:")
print("Age:", track.age)
print("Missed frames:", track.time_since_update)

track.update([110, 100, 210, 200])

print("\nAfter update:")
print("Hits:", track.hits)
print("Hit streak:", track.hit_streak)
print("Missed frames:", track.time_since_update)
print("Updated box:", track.box)


# ==========================================
# TEST 7: STATE TO BOUNDING BOX
# ==========================================

print("\nTEST 7: State to Bounding Box")

original_box = [100, 120, 200, 300]

state = convert_bbox_to_state(original_box)

reconstructed_box = convert_state_to_bbox(state)

print("Original box:", original_box)
print("Reconstructed box:", reconstructed_box)


# ==========================================
# TEST 8: TRACKER INITIALIZATION
# ==========================================

print("\nTEST 8: SORT Tracker Initialization")

tracker = SortTracker()

print("Maximum age:", tracker.max_age)
print("Minimum hits:", tracker.min_hits)
print("IoU threshold:", tracker.iou_threshold)
print("Active tracks:", tracker.tracks)
print("Next ID:", tracker.next_id)


# ==========================================
# TEST 9: TRACK PREDICTION
# ==========================================

print("\nTEST 9: SORT Track Prediction")

tracker = SortTracker()

track = Track(
    track_id=1,
    box=[100, 100, 200, 200],
    class_id=16,
    class_name="dog"
)

track.kalman.state[4] = 10
track.kalman.state[5] = 5

tracker.tracks.append(track)

predicted_boxes = tracker.predict_tracks()

print("Predicted boxes:", predicted_boxes)
print("Track age:", track.age)
print("Missed frames:", track.time_since_update)


# ==========================================
# TEST 10: IOU ASSOCIATION MATRIX
# ==========================================

print("\nTEST 10: IoU Association Matrix")

tracker = SortTracker()

tracker.tracks = [
    Track(1, [100, 100, 200, 200], 16, "dog"),
    Track(2, [300, 100, 400, 200], 0, "person")
]

predicted_boxes = [
    [100, 100, 200, 200],
    [300, 100, 400, 200]
]

detections = [
    {
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.95,
        "box": [105, 105, 205, 205]
    },
    {
        "class_id": 0,
        "class_name": "person",
        "confidence": 0.90,
        "box": [305, 105, 405, 205]
    },
    {
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.85,
        "box": [500, 500, 600, 600]
    }
]

iou_matrix = tracker.build_iou_matrix(
    predicted_boxes,
    detections
)

print("IoU Matrix:")
print(iou_matrix)
print("Matrix shape:", iou_matrix.shape)


# ==========================================
# TEST 11: DETECTION ASSOCIATION
# ==========================================

print("\nTEST 11: SORT Detection Association")

matches, unmatched_tracks, unmatched_detections = (
    tracker.associate_detections(iou_matrix)
)

print("Matches:", matches)
print("Unmatched tracks:", unmatched_tracks)
print("Unmatched detections:", unmatched_detections)


# ==========================================
# TEST 12: UPDATE AND CREATE TRACKS
# ==========================================

print("\nTEST 12: Update and Create Tracks")

tracker = SortTracker()

tracker.tracks = [
    Track(1, [100, 100, 200, 200], 16, "dog"),
    Track(2, [300, 100, 400, 200], 0, "person")
]

tracker.next_id = 3

predicted_boxes = [
    [100, 100, 200, 200],
    [300, 100, 400, 200]
]

iou_matrix = tracker.build_iou_matrix(
    predicted_boxes,
    detections
)

matches, unmatched_tracks, unmatched_detections = (
    tracker.associate_detections(iou_matrix)
)

tracker.update_matched_tracks(matches, detections)

tracker.create_new_tracks(
    unmatched_detections,
    detections
)

for track in tracker.tracks:

    print(
        "ID:", track.track_id,
        "Class:", track.class_name,
        "Hits:", track.hits,
        "Box:", track.box
    )


# ==========================================
# TEST 13: TRACK DELETION
# ==========================================

print("\nTEST 13: Track Deletion")

tracker = SortTracker(max_age=5)

tracker.tracks = [
    Track(1, [100, 100, 200, 200], 16, "dog"),
    Track(2, [300, 100, 400, 200], 0, "person"),
    Track(3, [500, 100, 600, 200], 2, "car")
]

tracker.tracks[0].time_since_update = 2
tracker.tracks[1].time_since_update = 5
tracker.tracks[2].time_since_update = 6

print("Tracks before deletion:")

for track in tracker.tracks:
    print(track.track_id, track.time_since_update)

tracker.remove_old_tracks()

print("\nTracks after deletion:")

for track in tracker.tracks:
    print(track.track_id, track.time_since_update)


# ==========================================
# TEST 14: COMPLETE SORT PIPELINE
# ==========================================

print("\nTEST 14: Complete SORT Pipeline")

tracker = SortTracker(
    max_age=5,
    min_hits=2,
    iou_threshold=0.3
)

frame_1 = [
    {
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.95,
        "box": [100, 100, 200, 200]
    }
]

frame_2 = [
    {
        "class_id": 16,
        "class_name": "dog",
        "confidence": 0.94,
        "box": [105, 100, 205, 200]
    }
]

print("\nFrame 1:")

active_tracks = tracker.update(frame_1)

print("Confirmed tracks:", [
    track.track_id for track in active_tracks
])

print("All tracks:", [
    track.track_id for track in tracker.tracks
])

print("\nFrame 2:")

active_tracks = tracker.update(frame_2)

print("Confirmed tracks:", [
    track.track_id for track in active_tracks
])

for track in active_tracks:

    print(
        "ID:", track.track_id,
        "Class:", track.class_name,
        "Hits:", track.hits,
        "Hit streak:", track.hit_streak,
        "Box:", track.box
    )


# ==========================================
# TEST 15: EMPTY DETECTIONS
# ==========================================

print("\nTEST 15: Empty Detection Handling")

active_tracks = tracker.update([])

print("Confirmed tracks:", [
    track.track_id for track in active_tracks
])

print("All tracks:", [
    track.track_id for track in tracker.tracks
])

print("Missed frames:", [
    track.time_since_update for track in tracker.tracks
])


# ==========================================
# FINAL RESULT
# ==========================================

print("\nALL TESTS COMPLETED.")


def test_prediction_only():

    tracker = SortTracker(
        max_age=5,
        min_hits=1,
        iou_threshold=0.3
    )

    detection = {
        "class_id": 39,
        "class_name": "bottle",
        "confidence": 0.95,
        "box": [100, 100, 200, 200]
    }

    # Frame 1: Create a track
    tracks = tracker.update([detection])

    assert len(tracks) == 1

    original_id = tracks[0].track_id

    # Frame 2: Predict without YOLO
    tracks = tracker.predict_only()

    assert len(tracks) == 1
    assert tracks[0].track_id == original_id
    assert tracks[0].time_since_update == 1

    # Frame 3: Predict without YOLO again
    tracks = tracker.predict_only()

    assert len(tracks) == 1
    assert tracks[0].time_since_update == 2

    print("Prediction-only test passed.")


if __name__ == "__main__":
    test_prediction_only()
