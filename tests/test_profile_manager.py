import tempfile
import unittest
from pathlib import Path

from core.profile_manager import ProfileManager


class ProfileManagerTests(unittest.TestCase):
    def test_loads_sonic_profile(self):
        profiles_dir = Path(__file__).resolve().parents[1] / "profiles"
        profile = ProfileManager(profiles_dir).load("sonic")

        self.assertEqual(profile["id"], "sonic")
        self.assertIn("gift", profile["rules"])

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = ProfileManager(folder)
            with self.assertRaises(ValueError):
                manager.load("../outside")

    def test_missing_profile_has_clear_error(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = ProfileManager(folder)
            with self.assertRaises(ValueError):
                manager.load("missing")


if __name__ == "__main__":
    unittest.main()
