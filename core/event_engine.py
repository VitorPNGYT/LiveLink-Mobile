"""Platform-independent event processing for LiveLink Mobile."""

from copy import deepcopy
from typing import Any


DEFAULT_RULES: dict[str, dict[str, Any]] = {
    "comment": {
        "action": "overlay",
        "message": "Novo comentário recebido!",
    },
    "like": {
        "action": "overlay",
        "message": "A meta de likes foi atingida!",
    },
    "gift": {
        "action": "game",
        "command": "special_event",
    },
}


class EventEngine:
    """Validate incoming events and translate them into safe action descriptions.

    This class does not connect to streaming platforms, draw overlays, or control
    games. It only produces structured actions for those future components.
    """

    ALLOWED_ACTIONS = {"overlay", "game"}

    def __init__(self, rules: dict[str, dict[str, Any]] | None = None) -> None:
        self.rules = deepcopy(rules if rules is not None else DEFAULT_RULES)

    def register_rule(
        self,
        event_type: str,
        action: str,
        payload: dict[str, Any],
    ) -> None:
        """Register or replace a rule for an event type."""
        normalized_type = self._validate_event_type(event_type)

        if action not in self.ALLOWED_ACTIONS:
            raise ValueError(f"Unsupported action: {action}")

        if not isinstance(payload, dict):
            raise TypeError("payload must be a dictionary")
        if "action" in payload:
            raise ValueError("payload cannot override the action")

        self.rules[normalized_type] = {
            "action": action,
            **deepcopy(payload),
        }

    def process_event(self, event: dict[str, Any]) -> dict[str, Any]:
        """Convert one event into a structured result."""
        if not isinstance(event, dict):
            raise TypeError("event must be a dictionary")

        event_type = self._validate_event_type(event.get("type", ""))
        username = event.get("username", "Viewer")

        if not isinstance(username, str):
            username = "Viewer"

        username = username.strip()[:50] or "Viewer"
        rule = self.rules.get(event_type)

        if rule is None:
            return {
                "status": "ignored",
                "event_type": event_type,
                "reason": "no_rule_registered",
            }

        action = rule.get("action")
        if action not in self.ALLOWED_ACTIONS:
            return {
                "status": "error",
                "event_type": event_type,
                "reason": "invalid_rule_action",
            }

        action_data = {
            key: deepcopy(value)
            for key, value in rule.items()
            if key != "action"
        }

        return {
            "status": "accepted",
            "event_type": event_type,
            "username": username,
            "action": action,
            "payload": action_data,
        }

    @staticmethod
    def _validate_event_type(event_type: Any) -> str:
        if not isinstance(event_type, str):
            raise TypeError("event type must be a string")

        normalized = event_type.strip().lower()
        if not normalized or len(normalized) > 40:
            raise ValueError("event type must contain between 1 and 40 characters")

        return normalized
