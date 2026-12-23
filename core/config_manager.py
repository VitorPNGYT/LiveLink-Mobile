"""Load and save local LiveLink Mobile configuration files."""

import json
from copy import deepcopy
from pathlib import Path
from typing import Any


DEFAULT_CONFIG: dict[str, Any] = {
    "app_name": "LiveLink Mobile",
    "version": "0.1.0-dev",
    "platforms": {
        "tiktok": {"enabled": True},
        "youtube": {"enabled": True},
    },
    "overlay": {
        "enabled": True,
        "theme": "gaming-modern",
    },
}


class ConfigManager:
    """Small JSON configuration helper."""

    def __init__(self, path: str | Path = "livelink_config.json") -> None:
        self.path = Path(path)

    def load(self) -> dict[str, Any]:
        """Load configuration, creating defaults when no file exists."""
        if not self.path.exists():
            config = deepcopy(DEFAULT_CONFIG)
            self.save(config)
            return config

        try:
            with self.path.open("r", encoding="utf-8") as config_file:
                data = json.load(config_file)
        except (json.JSONDecodeError, OSError) as error:
            raise ValueError(f"Could not read configuration: {error}") from error

        if not isinstance(data, dict):
            raise ValueError("Configuration root must be a JSON object")

        return data

    def save(self, config: dict[str, Any]) -> None:
        """Save configuration as readable UTF-8 JSON."""
        if not isinstance(config, dict):
            raise TypeError("config must be a dictionary")

        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as config_file:
            json.dump(config, config_file, ensure_ascii=False, indent=2)
            config_file.write("\n")
