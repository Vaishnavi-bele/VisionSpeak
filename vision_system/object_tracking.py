import math
import numpy as np
from scipy.optimize import linear_sum_assignment

# ==========================================
# STEP 1: BOUNDING BOX TO STATE
# ==========================================

def convert_bbox_to_state(box):

    if len(box) != 4:
        raise ValueError("Bounding box must contain 4 coordinates.")

    x1, y1, x2, y2 = box

    width = x2 - x1
    height = y2 - y1

    if width <= 0 or height <= 0:
        raise ValueError("Bounding box dimensions must be positive.")

    center_x = (x1 + x2) / 2
    center_y = (y1 + y2) / 2

    area = width * height
    aspect_ratio = width / height

    return [
        center_x,
        center_y,
        area,
        aspect_ratio
    ]


# ==========================================
# STEP 2: KALMAN FILTER
# ==========================================

class KalmanFilter:

    def __init__(self, initial_state):

        self.state = np.array(initial_state, dtype=float)

        # State transition matrix
        self.F = np.eye(7)

        self.F[0, 4] = 1
        self.F[1, 5] = 1
        self.F[2, 6] = 1

        # Measurement matrix
        self.H = np.zeros((4, 7))

        self.H[0, 0] = 1
        self.H[1, 1] = 1
        self.H[2, 2] = 1
        self.H[3, 3] = 1

        # State covariance
        self.P = np.eye(7) * 10

        # Process noise
        self.Q = np.eye(7) * 0.01

        # Measurement noise
        self.R = np.eye(4) * 1.0

    def predict(self):

        self.state = self.F @ self.state

        self.P = (
            self.F @ self.P @ self.F.T
            + self.Q
        )

        return self.state

    def update(self, measurement):

        measurement = np.array(measurement, dtype=float)

        y = measurement - (self.H @ self.state)

        S = self.H @ self.P @ self.H.T + self.R

        K = self.P @ self.H.T @ np.linalg.inv(S)

        self.state = self.state + K @ y

        identity = np.eye(7)

        self.P = (
            identity - K @ self.H
        ) @ self.P

        return self.state


# ==========================================
# STEP 3: TRACK CLASS
# ==========================================

class Track:

    def __init__(self, track_id, box, class_id, class_name):

        self.track_id = track_id
        self.class_id = class_id
        self.class_name = class_name

        measurement = convert_bbox_to_state(box)

        initial_state = measurement + [0, 0, 0]

        self.kalman = KalmanFilter(initial_state)

        # Track statistics
        self.hits = 1
        self.hit_streak = 1
        self.age = 1
        self.time_since_update = 0

        self.box = box

    def predict(self):

        predicted_state = self.kalman.predict()

        self.age += 1
        self.time_since_update += 1

        return predicted_state

    def update(self, box):

        # Reset consecutive hits if a frame was missed
        if self.time_since_update > 1:
            self.hit_streak = 0

        measurement = convert_bbox_to_state(box)

        updated_state = self.kalman.update(measurement)

        self.box = box

        self.hits += 1
        self.hit_streak += 1

        self.time_since_update = 0

        return updated_state


# ==========================================
# STEP 4: CALCULATE IOU
# ==========================================

def calculate_iou(box_a, box_b):

    x1 = max(box_a[0], box_b[0])
    y1 = max(box_a[1], box_b[1])

    x2 = min(box_a[2], box_b[2])
    y2 = min(box_a[3], box_b[3])

    width = max(0, x2 - x1)
    height = max(0, y2 - y1)

    intersection = width * height

    area_a = (
        (box_a[2] - box_a[0])
        * (box_a[3] - box_a[1])
    )

    area_b = (
        (box_b[2] - box_b[0])
        * (box_b[3] - box_b[1])
    )

    union = area_a + area_b - intersection

    if union <= 0:
        return 0.0

    return intersection / union


# ==========================================
# STEP 5: HUNGARIAN ALGORITHM
# ==========================================


def match_detections(iou_matrix, threshold=0.3):

    num_tracks, num_detections = iou_matrix.shape

    # Handle empty inputs
    if num_tracks == 0 or num_detections == 0:
        return (
            [],
            list(range(num_tracks)),
            list(range(num_detections))
        )

    # Create cost matrix
    cost_matrix = 1.0 - iou_matrix

    # Reject invalid matches before assignment
    invalid_cost = 1e6

    cost_matrix[iou_matrix < threshold] = invalid_cost

    # Hungarian assignment
    rows, cols = linear_sum_assignment(cost_matrix)

    matches = []

    unmatched_tracks = set(range(num_tracks))
    unmatched_detections = set(range(num_detections))

    for row, col in zip(rows, cols):

        if iou_matrix[row, col] >= threshold:

            matches.append((row, col))

            unmatched_tracks.discard(row)
            unmatched_detections.discard(col)

    return (
        matches,
        sorted(unmatched_tracks),
        sorted(unmatched_detections)
    )



# ==========================================
# STEP 6: STATE TO BOUNDING BOX
# ==========================================

def convert_state_to_bbox(state):

    center_x, center_y, area, aspect_ratio = state[:4]

    if area <= 0 or aspect_ratio <= 0:
        raise ValueError("Area and aspect ratio must be positive.")

    width = math.sqrt(area * aspect_ratio)

    height = area / width

    x1 = center_x - width / 2
    y1 = center_y - height / 2

    x2 = center_x + width / 2
    y2 = center_y + height / 2

    return [x1, y1, x2, y2]


# ==========================================
# STEP 7: SORT TRACKER
# ==========================================

class SortTracker:

    def __init__(self, max_age=5, min_hits=2, iou_threshold=0.3):

        self.max_age = max_age
        self.min_hits = min_hits
        self.iou_threshold = iou_threshold

        self.tracks = []

        self.next_id = 1

        print("SORT tracker initialized.")

    # --------------------------------------
    # STEP 7.1: PREDICT EXISTING TRACKS
    # --------------------------------------

    
    def predict_tracks(self):

        predicted_boxes = []

        for track in self.tracks:

            predicted_state = track.predict()

            try:
                predicted_box = convert_state_to_bbox(
                    predicted_state
                )

            except ValueError:
                predicted_box = track.box

            # Store the predicted position
            track.box = predicted_box

            predicted_boxes.append(predicted_box)

        return predicted_boxes


    def predict_only(self):

        # 1. Predict existing object positions
        self.predict_tracks()

        # 2. Remove expired tracks
        self.remove_old_tracks()

        # 3. Return confirmed tracks, including predicted positions
        active_tracks = [
            track
            for track in self.tracks
            if track.hit_streak >= self.min_hits
            and track.time_since_update <= self.max_age
        ]

        return active_tracks

    # --------------------------------------
    # STEP 7.2: BUILD IOU MATRIX
    # --------------------------------------

    def build_iou_matrix(self, predicted_boxes, detections):

        iou_matrix = np.zeros(
            (len(predicted_boxes), len(detections))
        )

        for i, predicted_box in enumerate(predicted_boxes):

            for j, detection in enumerate(detections):

                # Only match objects of the same class
                if self.tracks[i].class_id != detection["class_id"]:
                    continue

                iou = calculate_iou(
                    predicted_box,
                    detection["box"]
                )

                iou_matrix[i, j] = iou

        return iou_matrix

    # --------------------------------------
    # STEP 7.3: ASSOCIATE DETECTIONS
    # --------------------------------------

    def associate_detections(self, iou_matrix):

        matches, unmatched_tracks, unmatched_detections = (
            match_detections(
                iou_matrix,
                threshold=self.iou_threshold
            )
        )

        return matches, unmatched_tracks, unmatched_detections

    # --------------------------------------
    # STEP 7.4: UPDATE MATCHED TRACKS
    # --------------------------------------

    def update_matched_tracks(self, matches, detections):

        for track_index, detection_index in matches:

            track = self.tracks[track_index]

            detection = detections[detection_index]

            track.update(detection["box"])

    # --------------------------------------
    # STEP 7.5: CREATE NEW TRACKS
    # --------------------------------------

    def create_new_tracks(self, unmatched_detections, detections):

        for detection_index in unmatched_detections:

            detection = detections[detection_index]

            new_track = Track(
                track_id=self.next_id,
                box=detection["box"],
                class_id=detection["class_id"],
                class_name=detection["class_name"]
            )

            self.tracks.append(new_track)

            self.next_id += 1

    # --------------------------------------
    # STEP 7.6: REMOVE OLD TRACKS
    # --------------------------------------

    def remove_old_tracks(self):

        self.tracks = [
            track
            for track in self.tracks
            if track.time_since_update <= self.max_age
        ]

    # --------------------------------------
    # STEP 7.7: COMPLETE UPDATE PIPELINE
    # --------------------------------------

    def update(self, detections):

        # 1. Predict existing tracks
        predicted_boxes = self.predict_tracks()

        # 2. Build IoU matrix
        iou_matrix = self.build_iou_matrix(
            predicted_boxes,
            detections
        )

        # 3. Associate tracks with detections
        matches, unmatched_tracks, unmatched_detections = (
            self.associate_detections(iou_matrix)
        )

        # 4. Update matched tracks
        self.update_matched_tracks(
            matches,
            detections
        )

        # 5. Create new tracks
        self.create_new_tracks(
            unmatched_detections,
            detections
        )

        # 6. Remove old tracks
        self.remove_old_tracks()

        # 7. Return confirmed and currently detected tracks
        active_tracks = [
            track
            for track in self.tracks
            if track.hit_streak >= self.min_hits
            and track.time_since_update == 0
        ]

        return active_tracks
