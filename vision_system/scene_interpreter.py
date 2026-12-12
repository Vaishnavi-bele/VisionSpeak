from collections import Counter
from math import hypot

class SceneInterpreter:

    def __init__(
        self,
        memory_frames=2,
        smoothing_alpha=0.65
    ):
        self.memory_frames = memory_frames
        self.smoothing_alpha = smoothing_alpha

        self.frame_count = 0
        self.active_objects = {}

    # -----------------------------------------
    # GET OBJECT POSITION
    # -----------------------------------------

    def get_position(self, box, frame_width, frame_height):

        if frame_width <= 0 or frame_height <= 0:
            raise ValueError("Frame dimensions must be positive.")

        x1, y1, x2, y2 = box

        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2

        horizontal_ratio = center_x / frame_width
        vertical_ratio = center_y / frame_height

        if horizontal_ratio < 0.33:
            horizontal = "left"
        elif horizontal_ratio > 0.66:
            horizontal = "right"
        else:
            horizontal = "center"

        if vertical_ratio < 0.33:
            vertical = "top"
        elif vertical_ratio > 0.66:
            vertical = "bottom"
        else:
            vertical = "middle"

        return f"{vertical}-{horizontal}"

    # -----------------------------------------
    # SMOOTH BOUNDING BOX
    # -----------------------------------------

    def smooth_box(self, previous_box, current_box):

        alpha = self.smoothing_alpha

        return tuple(
            alpha * float(current)
            + (1 - alpha) * float(previous)
            for previous, current in zip(
                previous_box,
                current_box
            )
        )

    # -----------------------------------------
    # UPDATE OBJECT MEMORY
    # -----------------------------------------

    def update_object_memory(
        self,
        tracks,
        frame_width,
        frame_height
    ):

        self.frame_count += 1

        # Update currently detected objects
        for track in tracks:

            track_id = track.track_id

            current_box = tuple(
                float(value) for value in track.box
            )

            if track_id in self.active_objects:

                previous_box = self.active_objects[
                    track_id
                ]["box"]

                current_box = self.smooth_box(
                    previous_box,
                    current_box
                )

            position = self.get_position(
                current_box,
                frame_width,
                frame_height
            )

            self.active_objects[track_id] = {
                "track_id": track_id,
                "class_name": track.class_name,
                "box": current_box,
                "position": position,
                "last_seen": self.frame_count
            }

        # Remove expired objects
        expired_ids = []

        for track_id, obj in self.active_objects.items():

            missing_frames = (
                self.frame_count - obj["last_seen"]
            )

            if missing_frames > self.memory_frames:
                expired_ids.append(track_id)

        for track_id in expired_ids:
            del self.active_objects[track_id]

        # Build memory result
        objects = []

        for obj in self.active_objects.values():

            missing_frames = (
                self.frame_count - obj["last_seen"]
            )

            objects.append({
                "track_id": obj["track_id"],
                "class_name": obj["class_name"],
                "box": obj["box"],
                "position": obj["position"],
                "is_stale": missing_frames > 0,
                "stale_frames": missing_frames
            })

        return objects

    # -----------------------------------------
    # GET SPATIAL RELATIONSHIP
    # -----------------------------------------

    def get_relationship(self, first, second):

        x1, y1, x2, y2 = first
        a1, b1, a2, b2 = second

        center_x1 = (x1 + x2) / 2
        center_y1 = (y1 + y2) / 2

        center_x2 = (a1 + a2) / 2
        center_y2 = (b1 + b2) / 2

        width1 = max(x2 - x1, 1)
        width2 = max(a2 - a1, 1)

        height1 = max(y2 - y1, 1)
        height2 = max(b2 - b1, 1)

        horizontal_distance = center_x2 - center_x1
        vertical_distance = center_y2 - center_y1

        # Relative thresholds based on object dimensions
        horizontal_threshold = (
            0.15 * (width1 + width2) / 2
        )

        vertical_threshold = (
            0.15 * (height1 + height2) / 2
        )

        relationships = []

        if horizontal_distance < -horizontal_threshold:
            relationships.append("left of")

        elif horizontal_distance > horizontal_threshold:
            relationships.append("right of")

        if vertical_distance < -vertical_threshold:
            relationships.append("above")

        elif vertical_distance > vertical_threshold:
            relationships.append("below")

        return relationships

    # -----------------------------------------
    # PLURALIZE OBJECT NAMES
    # -----------------------------------------

    def pluralize(self, name):

        irregular = {
            "person": "people",
            "mouse": "mice",
            "toothbrush": "toothbrushes",
            "knife": "knives"
        }

        if name in irregular:
            return irregular[name]

        if name.endswith(("s", "x", "z", "ch", "sh")):
            return name + "es"

        if (
            name.endswith("y")
            and len(name) > 1
            and name[-2] not in "aeiou"
        ):
            return name[:-1] + "ies"

        return name + "s"

    # -----------------------------------------
    # GENERATE OBJECT SUMMARY
    # -----------------------------------------

    def generate_object_summary(self, class_counts):

        descriptions = []

        for name, quantity in class_counts.items():

            readable_name = name.replace("_", " ")

            if quantity == 1:
                descriptions.append(
                    f"1 {readable_name}"
                )
            else:
                plural = self.pluralize(readable_name)

                descriptions.append(
                    f"{quantity} {plural}"
                )

        return ", ".join(descriptions)

    # -----------------------------------------
    # GENERATE POSITION SUMMARY
    # -----------------------------------------

    def generate_position_summary(self, objects):

        position_counts = Counter(
            (obj["class_name"], obj["position"])
            for obj in objects
        )

        descriptions = []

        for (class_name, position), quantity in (
            position_counts.items()
        ):

            name = class_name.replace("_", " ")
            position = position.replace("-", " ")

            if quantity == 1:
                descriptions.append(
                    f"A {name} is in the {position} area."
                )
            else:
                plural = self.pluralize(name)

                descriptions.append(
                    f"{quantity} {plural} are in the "
                    f"{position} area."
                )

        return descriptions

    # -----------------------------------------
    # INTERPRET SCENE
    # -----------------------------------------

    def interpret(self, tracks, frame_shape):

        frame_height, frame_width = frame_shape[:2]

        # Update temporal object memory
        objects = self.update_object_memory(
            tracks,
            frame_width,
            frame_height
        )

        # Separate visible and temporarily remembered objects
        visible_objects = [
            obj for obj in objects
            if not obj["is_stale"]
        ]

        # -------------------------------------
        # HANDLE EMPTY SCENE
        # -------------------------------------

        if not visible_objects:

            return {
                "object_count": 0,
                "class_counts": {},
                "objects": objects,
                "visible_objects": [],
                "relationships": [],
                "description": (
                    "I cannot see any objects right now."
                )
            }

        # -------------------------------------
        # COUNT VISIBLE OBJECTS
        # -------------------------------------

        class_counts = Counter(
            obj["class_name"]
            for obj in visible_objects
        )

        # -------------------------------------
        # POSITION DESCRIPTIONS
        # -------------------------------------

        descriptions = self.generate_position_summary(
            visible_objects
        )

        # -------------------------------------
        # FIND SPATIAL RELATIONSHIPS
        # -------------------------------------

        relationships = []

        for i in range(len(visible_objects)):

            for j in range(i + 1, len(visible_objects)):

                first = visible_objects[i]
                second = visible_objects[j]

                relations = self.get_relationship(
                    first["box"],
                    second["box"]
                )

                for relation in relations:

                    relationships.append({
                        "object_1": first["class_name"],
                        "object_2": second["class_name"],
                        "object_1_id": first["track_id"],
                        "object_2_id": second["track_id"],
                        "relationship": relation
                    })

        # -------------------------------------
        # GENERATE NATURAL DESCRIPTION
        # -------------------------------------

        count = len(visible_objects)

        if count == 1:
            summary = "I can see 1 object."
        else:
            summary = f"I can see {count} objects."

        object_summary = self.generate_object_summary(
            class_counts
        )

        description = (
            f"{summary} They are: {object_summary}. "
            + " ".join(descriptions)
        )

        return {
            "object_count": count,
            "class_counts": dict(class_counts),
            "objects": objects,
            "visible_objects": visible_objects,
            "relationships": relationships,
            "description": description
        }
