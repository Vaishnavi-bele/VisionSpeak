import pytest

from ai_intelligence.knowledge_base import KnowledgeBase

@pytest.fixture
def kb():
    return KnowledgeBase()


@pytest.mark.parametrize(
    "object_name",
    [
        "person",
        "bottle",
        "cup",
        "chair",
        "laptop",
        "cell phone",
        "dog",
    ],
)
def test_supported_objects_have_explanations(kb, object_name):
    result = kb.get_explanation(object_name)

    assert result["found"] is True
    assert result["category"] != "Unknown"
    assert result["description"]
    assert result["purpose"]
    assert result["source"] == "local_knowledge"


def test_unknown_object_returns_fallback(kb):
    result = kb.get_explanation("spaceship")

    assert result["found"] is False
    assert result["category"] == "Unknown"
    assert result["source"] == "fallback"


@pytest.mark.parametrize(
    "object_name, expected",
    [
        ("cell phone", "cell phone"),
        ("cell_phone", "cell phone"),
        ("  bottle  ", "bottle"),
        ("PERSON", "person"),
    ],
)
def test_object_name_normalization(kb, object_name, expected):
    assert kb.normalize_name(object_name) == expected


def test_get_supported_objects_returns_sorted_list(kb):
    objects = kb.get_supported_objects()

    assert isinstance(objects, list)
    assert objects == sorted(objects)
    assert len(objects) > 0


def test_is_supported(kb):
    assert kb.is_supported("bottle")
    assert kb.is_supported("cell_phone")
    assert not kb.is_supported("spaceship")


def test_explanation_contains_fun_fact(kb):
    result = kb.get_explanation("dog")

    assert result["found"] is True
    assert result["fun_fact"]
