import pytest

from ai_intelligence.explanation_service import ExplanationService

@pytest.fixture
def service():
    return ExplanationService()


def test_explain_known_object(service):
    result = service.explain("bottle")

    assert result["success"] is True
    assert result["source"] == "local_knowledge"
    assert result["name"] == "Bottle"
    assert result["category"] != "Unknown"
    assert result["description"]
    assert result["purpose"]
    assert result["fun_fact"]


def test_explain_another_known_object(service):
    result = service.explain("keyboard")

    assert result["success"] is True
    assert result["source"] == "local_knowledge"
    assert result["name"] == "Keyboard"


def test_unknown_object_without_image(service):
    result = service.explain("spaceship")

    assert result["success"] is False
    assert result["source"] == "unknown"
    assert result["category"] == "Unknown"
    assert result["requires_vision"] is True
    assert result["message"]


def test_unknown_object_with_image_placeholder(service):
    result = service.explain(
        "unknown_object",
        image=object()
    )

    assert result["success"] is False
    assert result["source"] == "vision_fallback_pending"
    assert result["requires_vision"] is True
    assert result["description"]


def test_known_object_does_not_require_vision(service):
    result = service.explain(
        "bottle",
        image=object()
    )

    assert result["success"] is True
    assert result["source"] == "local_knowledge"


def test_unknown_object_has_empty_purpose_and_fun_fact(service):
    result = service.explain("spaceship")

    assert result["purpose"] == ""
    assert result["fun_fact"] == ""


def test_object_name_normalization(service):
    result = service.explain("  CELL_PHONE  ")

    assert result["success"] is True
    assert result["name"] == "Cell Phone"
