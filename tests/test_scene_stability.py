import pytest

from vision_system.scene_interpreter import SceneInterpreter

class FakeTrack:
    def __init__(self, track_id, class_name, box):
        self.track_id = track_id
        self.class_name = class_name
        self.box = box


@pytest.fixture
def interpreter():
    return SceneInterpreter(memory_frames=2)


@pytest.fixture
def frame_shape():
    return (480, 640, 3)


def test_initial_detection(interpreter, frame_shape):
    tracks = [
        FakeTrack(1, "bottle", (100, 100, 180, 250)),
        FakeTrack(2, "person", (350, 80, 500, 400))
    ]

    scene = interpreter.interpret(tracks, frame_shape)

    assert scene["object_count"] == 2
    assert len(scene["visible_objects"]) == 2


def test_temporary_detection_gap(interpreter, frame_shape):
    bottle = FakeTrack(1, "bottle", (100, 100, 180, 250))
    person = FakeTrack(2, "person", (350, 80, 500, 400))

    interpreter.interpret([bottle, person], frame_shape)

    scene = interpreter.interpret([person], frame_shape)

    assert scene["object_count"] == 1
    assert len(scene["objects"]) == 2

    stale_bottle = next(
        obj for obj in scene["objects"]
        if obj["track_id"] == 1
    )

    assert stale_bottle["is_stale"] is True
    assert stale_bottle["stale_frames"] == 1


def test_object_returns_with_same_tracking_id(interpreter, frame_shape):
    bottle = FakeTrack(1, "bottle", (100, 100, 180, 250))
    person = FakeTrack(2, "person", (350, 80, 500, 400))

    interpreter.interpret([bottle, person], frame_shape)
    interpreter.interpret([person], frame_shape)

    scene = interpreter.interpret([bottle, person], frame_shape)

    assert scene["object_count"] == 2

    returned_bottle = next(
        obj for obj in scene["visible_objects"]
        if obj["track_id"] == 1
    )

    assert returned_bottle["is_stale"] is False
    assert returned_bottle["stale_frames"] == 0


def test_expired_object_removal(interpreter, frame_shape):
    bottle = FakeTrack(1, "bottle", (100, 100, 180, 250))
    person = FakeTrack(2, "person", (350, 80, 500, 400))

    interpreter.interpret([bottle, person], frame_shape)

    # Three missing frames exceed memory_frames=2.
    for _ in range(3):
        scene = interpreter.interpret([person], frame_shape)

    assert scene["object_count"] == 1
    assert len(scene["objects"]) == 1
    assert scene["objects"][0]["track_id"] == 2


def test_class_counting(interpreter, frame_shape):
    tracks = [
        FakeTrack(1, "person", (350, 80, 500, 400)),
        FakeTrack(2, "bottle", (200, 100, 250, 250)),
        FakeTrack(3, "bottle", (260, 100, 310, 250))
    ]

    scene = interpreter.interpret(tracks, frame_shape)

    assert scene["object_count"] == 3
    assert scene["class_counts"]["bottle"] == 2
    assert scene["class_counts"]["person"] == 1
