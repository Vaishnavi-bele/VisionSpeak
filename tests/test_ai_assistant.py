import pytest

from ai_intelligence.ai_assistant import AIAssistant

@pytest.fixture
def assistant():
    ai = AIAssistant()
    ai.start()

    yield ai

    ai.stop()


def create_scene(objects):
    return {
        "object_count": len(objects),
        "objects": objects
    }


def test_assistant_lifecycle():
    ai = AIAssistant()

    assert ai.status == "STOPPED"

    ai.start()
    assert ai.status == "RUNNING"

    ai.stop()
    assert ai.status == "STOPPED"


def test_explain_object(assistant):
    result = assistant.explain_object("dog")

    assert result["found"] is True
    assert result["name"] == "Dog"
    assert result["description"]


def test_explain_scene_with_multiple_objects(assistant):
    scene = create_scene([
        {
            "track_id": 1,
            "class_name": "person",
            "position": "middle-left"
        },
        {
            "track_id": 2,
            "class_name": "bottle",
            "position": "middle-right"
        },
        {
            "track_id": 3,
            "class_name": "chair",
            "position": "bottom-right"
        }
    ])

    result = assistant.explain_scene(scene)

    assert result["object_count"] == 3
    assert len(result["explanations"]) == 3
    assert "person" in result["response"].lower()
    assert "bottle" in result["response"].lower()

    for item in result["explanations"]:
        assert item["name"]
        assert item["position"]
        assert item["description"]


def test_empty_scene(assistant):
    result = assistant.explain_scene(create_scene([]))

    assert result["object_count"] == 0
    assert result["explanations"] == []
    assert "cannot see anything" in result["response"].lower()


def test_unknown_object(assistant):
    scene = create_scene([
        {
            "track_id": 1,
            "class_name": "spaceship",
            "position": "middle-left"
        }
    ])

    result = assistant.explain_scene(scene)

    assert result["object_count"] == 1
    assert result["explanations"][0]["category"] == "Unknown"
    assert result["explanations"][0]["description"]


def test_assistant_must_be_running():
    ai = AIAssistant()

    with pytest.raises(RuntimeError):
        ai.explain_scene(create_scene([]))


def test_visible_objects_take_priority(assistant):
    scene = {
        "objects": [
            {
                "track_id": 1,
                "class_name": "dog",
                "position": "middle-left"
            }
        ],
        "visible_objects": [
            {
                "track_id": 2,
                "class_name": "bottle",
                "position": "middle-right"
            }
        ]
    }

    result = assistant.explain_scene(scene)

    assert result["object_count"] == 1
    assert result["explanations"][0]["name"] == "Bottle"


def test_build_object_summary(assistant):
    objects = [
        {"class_name": "bottle"},
        {"class_name": "bottle"},
        {"class_name": "chair"}
    ]

    summary = assistant.build_object_summary(objects)

    assert "2 bottles" in summary
    assert "1 chair" in summary
