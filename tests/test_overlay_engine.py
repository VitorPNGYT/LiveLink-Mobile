import unittest

from overlay.overlay_engine import OverlayEngine


class OverlayEngineTests(unittest.TestCase):
    def setUp(self):
        self.overlay = OverlayEngine()

    def test_formats_overlay_action(self):
        result = self.overlay.format_event({
            "status": "accepted",
            "action": "overlay",
            "event_type": "comment",
            "username": "Viewer",
            "payload": {"message": "Hello!"},
        })

        self.assertTrue(result["visible"])
        self.assertEqual(result["text"], "Hello!")

    def test_hides_non_overlay_action(self):
        result = self.overlay.format_event({
            "status": "accepted",
            "action": "game",
            "event_type": "gift",
            "username": "Viewer",
            "payload": {"command": "special"},
        })

        self.assertFalse(result["visible"])


if __name__ == "__main__":
    unittest.main()
