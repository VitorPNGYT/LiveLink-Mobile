"""Prepare overlay messages from accepted event-engine results."""


class OverlayEngine:
    """Format overlay notifications without drawing system-level windows."""

    def format_event(self, result: dict) -> dict:
        if result.get("status") != "accepted" or result.get("action") != "overlay":
            return {"visible": False, "text": ""}

        payload = result.get("payload", {})
        message = payload.get("message", "Novo evento recebido!")
        username = result.get("username", "Viewer")

        return {
            "visible": True,
            "text": str(message)[:160],
            "username": str(username)[:50],
            "event_type": result.get("event_type", "unknown"),
        }
