import pytest

from vision_system.scene_interpreter import SceneInterpreter

class FakeTrack:
    def __init__(self, track_id, class_name, box):
        self.track_id = track_id
        self.class_name = class_name
        self.box = box


@pytest.fixture
def interpreter():
    return SceneInterpreter()


def create_track(track_id, class_name, box):
    return FakeTrack(track_id, class_name, box)


def test_multiple_objects(interpreter):
    tracks = [
        create_track(1, "person", [50, 100, 250, 450]),
        create_track(2, "bottle", [400, 200, 470, 350]),
        create_track(3, "chair", [550, 150, 750, 400])
    ]

    scene = interpreter.interpret(tracks, (480, 640, 3))

    assert scene["object_count"] == 3
    assert len(scene["visible_objects"]) == 3
    assert scene["class_counts"]["person"] == 1
    assert scene["class_counts"]["bottle"] == 1
    assert scene["class_counts"]["chair"] == 1


def test_repeated_objects(interpreter):
    tracks = [
        create_track(1, "bottle", [50, 100, 120, 250]),
        create_track(2, "bottle", [200, 100, 270, 250]),
        create_track(3, "person", [400, 100, 550, 450])
    ]

    scene = interpreter.interpret(tracks, (480, 640, 3))

    assert scene["object_count"] == 3
    assert scene["class_counts"]["bottle"] == 2
    assert scene["class_counts"]["person"] == 1
    assert "2 bottles" in scene["description"]


def test_empty_scene(interpreter):
    scene = interpreter.interpret([], (480, 640, 3))

    assert scene["object_count"] == 0
    assert scene["class_counts"] == {}
    assert scene["visible_objects"] == []
    assert scene["relationships"] == []
    assert "cannot see any objects" in scene["description"].lower()


def test_object_position_detection(interpreter):
    position = interpreter.get_position(
        [10, 10, 100, 100],
        640,
        480
    )

    assert position == "top-left"


def test_center_position_detection(interpreter):
    position = interpreter.get_position(
        [270, 190, 370, 290],
        640,
        480
    )

    assert position == "middle-center"


def test_bottom_right_position_detection(interpreter):
    position = interpreter.get_position(
        [500, 380, 600, 460],
        640,
        480
    )

    assert position == "bottom-right"


def test_spatial_relationship_detection(interpreter):
    first_box = [0, 0, 100, 100]
    second_box = [150, 0, 250, 100]

    result = interpreter.get_relationship(
        first_box,
        second_box
    )

    assert "right of" in result


def test_bounding_box_smoothing(interpreter):
    previous_box = (0, 0, 100, 100)
    current_box = (100, 100, 200, 200)

    result = interpreter.smooth_box(
        previous_box,
        current_box
    )

    assert result == (65.0, 65.0, 165.0, 165.0)


def test_pluralization(interpreter):
    assert interpreter.pluralize("person") == "people"
    assert interpreter.pluralize("mouse") == "mice"
    assert interpreter.pluralize("bottle") == "bottles"
    assert interpreter.pluralize("knife") == "knives"


def test_position_summary_groups_repeated_objects(interpreter):
    objects = [
        {
            "class_name": "bottle",
            "position": "middle-left"
        },
        {
            "class_name": "bottle",
            "position": "middle-left"
        }
    ]

    result = interpreter.generate_position_summary(objects)

    assert len(result) == 1
    assert "2 bottles" in result[0]
    assert "middle left" in result[0]


def test_invalid_frame_dimensions(interpreter):
    with pytest.raises(ValueError):
        interpreter.get_position(
            [10, 10, 100, 100],
            0,
            480
        )
