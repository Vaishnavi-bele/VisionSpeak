from ai_intelligence.knowledge_base import KnowledgeBase

class ExplanationService:

    def __init__(self):

        self.knowledge = KnowledgeBase()

    # -----------------------------------------
    # GET OBJECT EXPLANATION
    # -----------------------------------------

    def explain(self, object_name, image=None):

        # First check local knowledge
        information = self.knowledge.get_explanation(
            object_name
        )

        if information["found"]:

            return {
                "success": True,
                "source": "local_knowledge",
                "name": information["name"],
                "category": information["category"],
                "description": information["description"],
                "purpose": information["purpose"],
                "fun_fact": information["fun_fact"],
                "message": information["description"]
            }

        # Unknown object: prepare for future AI vision fallback
        return self._handle_unknown(
            object_name,
            image
        )

    # -----------------------------------------
    # HANDLE UNKNOWN OBJECT
    # -----------------------------------------

    def _handle_unknown(self, object_name, image):

        if image is None:

            message = (
                f"I detected something labelled {object_name}, "
                "but I need to inspect its image before "
                "I can explain it confidently."
            )

            return {
                "success": False,
                "source": "unknown",
                "name": object_name,
                "category": "Unknown",
                "description": message,
                "purpose": "",
                "fun_fact": "",
                "message": message,
                "requires_vision": True
            }

        # Vision-model integration will be added here.
        # Do not guess an explanation from the label alone.

        return {
            "success": False,
            "source": "vision_fallback_pending",
            "name": object_name,
            "category": "Unknown",
            "description": (
                "This object needs analysis by a vision-language model."
            ),
            "purpose": "",
            "fun_fact": "",
            "message": (
                "I need my visual learning system to examine this object."
            ),
            "requires_vision": True
        }
