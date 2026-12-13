import pytest

from ai_intelligence.event_manager import ObjectEventManager

@pytest.fixture
def manager():
    return ObjectEventManager(memory_frames=3)


def create_scene(objects=None, visible_objects=None):
    scene = {"objects": objects or []}

    if visible_objects is not None:
        scene["visible_objects"] = visible_objects

    return scene


def create_object(track_id, class_name="bottle"):
    return {
        "track_id": track_id,
        "class_name": class_name,
        "position": "middle-left"
    }


def test_new_object_detection(manager):
    scene = create_scene(
        visible_objects=[create_object(1)]
    )

    result = manager.process(scene)

    assert len(result) == 1
    assert result[0]["track_id"] == 1


def test_duplicate_announcement_prevention(manager):
    scene = create_scene(
        visible_objects=[create_object(1)]
    )

    first_result = manager.process(scene)
    second_result = manager.process(scene)

    assert len(first_result) == 1
    assert len(second_result) == 0


def test_new_tracking_id_detection(manager):
    manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    result = manager.process(
        create_scene(
            visible_objects=[create_object(2, "person")]
        )
    )

    assert len(result) == 1
    assert result[0]["track_id"] == 2
    assert result[0]["class_name"] == "person"


def test_object_remains_remembered_during_temporary_absence(manager):
    manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    # Object temporarily disappears.
    for _ in range(2):
        manager.process(create_scene(visible_objects=[]))

    # Same tracking ID returns before memory expires.
    result = manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    assert result == []


def test_expired_object_is_announced_again(manager):
    manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    # More than 3 frames without the object.
    for _ in range(4):
        manager.process(create_scene(visible_objects=[]))

    # The same ID is treated as a new object after expiry.
    result = manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    assert len(result) == 1
    assert result[0]["track_id"] == 1


def test_reset_clears_event_memory(manager):
    manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    manager.reset()

    assert manager.frame_count == 0
    assert manager.active_objects == {}

    result = manager.process(
        create_scene(visible_objects=[create_object(1)])
    )

    assert len(result) == 1


def test_visible_objects_take_priority(manager):
    scene = {
        "objects": [create_object(1, "dog")],
        "visible_objects": [create_object(2, "bottle")]
    }

    result = manager.process(scene)

    assert len(result) == 1
    assert result[0]["track_id"] == 2
    assert result[0]["class_name"] == "bottle"


def test_empty_scene_returns_no_new_objects(manager):
    result = manager.process(
        create_scene(visible_objects=[])
    )

    assert result == []
    assert manager.active_objects == {}
