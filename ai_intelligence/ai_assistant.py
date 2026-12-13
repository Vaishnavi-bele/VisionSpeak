from collections import Counter

from ai_intelligence.knowledge_base import KnowledgeBase
from ai_intelligence.event_manager import ObjectEventManager
class AIAssistant:

    def __init__(self):

        self.knowledge = KnowledgeBase()

        self.status = "STOPPED"

        self.event_manager = ObjectEventManager(
            memory_frames=30
        )

    # -----------------------------------------
    # START AI ASSISTANT
    # -----------------------------------------

    def start(self):

        self.status = "RUNNING"
        print("AI Assistant initialized.")

    # -----------------------------------------
    # STOP AI ASSISTANT
    # -----------------------------------------

    def stop(self):

        self.status = "STOPPED"
        self.event_manager.reset()

        print("AI Assistant stopped.")

    # -----------------------------------------
    # EXPLAIN INDIVIDUAL OBJECT
    # -----------------------------------------

    def explain_object(self, object_name):

        return self.knowledge.get_explanation(
            object_name
        )

    # -----------------------------------------
    # GET VISIBLE OBJECTS
    # -----------------------------------------

    def get_visible_objects(self, scene):

        return scene.get(
            "visible_objects",
            scene.get("objects", [])
        )

    # -----------------------------------------
    # BUILD OBJECT SUMMARY
    # -----------------------------------------

    def build_object_summary(self, objects):

        counts = Counter(
            obj["class_name"]
            for obj in objects
        )

        descriptions = []

        for name, quantity in counts.items():

            readable_name = name.replace("_", " ")

            if quantity == 1:

                descriptions.append(
                    f"1 {readable_name}"
                )

            else:

                descriptions.append(
                    f"{quantity} {readable_name}s"
                )

        return ", ".join(descriptions)

    # -----------------------------------------
    # EXPLAIN COMPLETE SCENE
    # -----------------------------------------

    def explain_scene(self, scene):

        if self.status != "RUNNING":

            raise RuntimeError(
                "AI Assistant is not running."
            )

        visible_objects = self.get_visible_objects(
            scene
        )

        if not visible_objects:

            return {
                "object_count": 0,
                "explanations": [],
                "response": (
                    "Hmm! I cannot see anything right now. "
                    "Show me something interesting!"
                )
            }

        explanations = []

        for obj in visible_objects:

            object_name = obj["class_name"]

            information = self.explain_object(
                object_name
            )

            position = obj["position"].replace(
                "-", " "
            )

            if information["found"]:

                explanation = {
                    "track_id": obj["track_id"],
                    "name": information["name"],
                    "position": position,
                    "category": information["category"],
                    "description": information["description"],
                    "purpose": information["purpose"],
                    "fun_fact": information["fun_fact"]
                }

            else:

                explanation = {
                    "track_id": obj["track_id"],
                    "name": object_name,
                    "position": position,
                    "category": "Unknown",
                    "description": information["description"],
                    "purpose": "",
                    "fun_fact": ""
                }

            explanations.append(explanation)

        object_summary = self.build_object_summary(
            visible_objects
        )

        response = (
            f"Hey! I can see {object_summary}. "
        )

        for item in explanations:

            response += (
                f"{item['name']} is in the "
                f"{item['position']} area. "
                f"{item['description']} "
            )

        return {
            "object_count": len(visible_objects),
            "explanations": explanations,
            "response": response.strip()
        }

    # -----------------------------------------
    # EXPLAIN NEW OBJECTS
    # -----------------------------------------

    def explain_new_objects(self, scene):

        if self.status != "RUNNING":

            raise RuntimeError(
                "AI Assistant is not running."
            )

        new_objects = self.event_manager.process(
            scene
        )

        if not new_objects:
            return []

        explanations = []

        for obj in new_objects:

            information = self.explain_object(
                obj["class_name"]
            )

            position = obj["position"].replace(
                "-", " "
            )

            if information["found"]:

                response = (
                    f"Hey! I found a {information['name']} "
                    f"in the {position} area! "
                    f"{information['description']}"
                )

            else:

                response = (
                    f"I spotted something called "
                    f"{obj['class_name']}, but I don't "
                    f"know much about it yet."
                )

            explanations.append({

                "track_id": obj["track_id"],

                "class_name": obj["class_name"],

                "response": response,

                "information": information

            })

        return explanations
