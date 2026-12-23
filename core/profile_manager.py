"""Load and validate local game interaction profiles."""

import json
from pathlib import Path
from typing import Any


class ProfileManager:
    def __init__(self, profiles_dir: str | Path = "profiles") -> None:
        self.profiles_dir = Path(profiles_dir)

    def load(self, profile_id: str) -> dict[str, Any]:
        if not profile_id or any(part in profile_id for part in ("/", "\\", "..")):
            raise ValueError("Invalid profile identifier")

        path = self.profiles_dir / f"{profile_id}.json"
        try:
            with path.open("r", encoding="utf-8") as profile_file:
                profile = json.load(profile_file)
        except FileNotFoundError as error:
            raise ValueError(f"Profile not found: {profile_id}") from error
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"Could not read profile: {error}") from error

        if not isinstance(profile, dict):
            raise ValueError("Profile must be a JSON object")
        if profile.get("id") != profile_id:
            raise ValueError("Profile id does not match its filename")
        if not isinstance(profile.get("rules"), dict):
            raise ValueError("Profile rules must be a JSON object")

        return profile
