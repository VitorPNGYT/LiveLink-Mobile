import unittest

from core.event_engine import EventEngine


class EventEngineTests(unittest.TestCase):
    def setUp(self):
        self.engine = EventEngine()

    def test_known_event_returns_action(self):
        result = self.engine.process_event({
            "type": "comment",
            "username": "ViewerOne",
        })

        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["action"], "overlay")
        self.assertEqual(result["username"], "ViewerOne")

    def test_unknown_event_is_ignored(self):
        result = self.engine.process_event({"type": "share"})

        self.assertEqual(result["status"], "ignored")

    def test_event_type_is_normalized(self):
        result = self.engine.process_event({"type": " LIKE "})

        self.assertEqual(result["event_type"], "like")
        self.assertEqual(result["status"], "accepted")

    def test_custom_rule_can_be_registered(self):
        self.engine.register_rule(
            "follow",
            "overlay",
            {"message": "Novo seguidor!"},
        )
        result = self.engine.process_event({"type": "follow"})

        self.assertEqual(result["payload"]["message"], "Novo seguidor!")

    def test_invalid_action_is_rejected(self):
        with self.assertRaises(ValueError):
            self.engine.register_rule("follow", "execute_code", {})

    def test_non_dictionary_event_is_rejected(self):
        with self.assertRaises(TypeError):
            self.engine.process_event("like")


if __name__ == "__main__":
    unittest.main()
