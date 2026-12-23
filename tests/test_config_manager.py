import json
import tempfile
import unittest
from pathlib import Path

from core.config_manager import ConfigManager


class ConfigManagerTests(unittest.TestCase):
    def test_creates_default_config(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "settings.json"
            config = ConfigManager(path).load()

            self.assertEqual(config["app_name"], "LiveLink Mobile")
            self.assertTrue(path.exists())

    def test_saves_and_loads_custom_config(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "settings.json"
            manager = ConfigManager(path)
            manager.save({"theme": "gaming-modern"})

            self.assertEqual(manager.load(), {"theme": "gaming-modern"})

    def test_rejects_non_object_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "settings.json"
            path.write_text(json.dumps(["not", "an", "object"]), encoding="utf-8")

            with self.assertRaises(ValueError):
                ConfigManager(path).load()


if __name__ == "__main__":
    unittest.main()
