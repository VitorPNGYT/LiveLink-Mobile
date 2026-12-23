"""Common interface for future live-platform event connectors."""

from collections.abc import Callable
from typing import Any


EventCallback = Callable[[dict[str, Any]], None]


class EventSource:
    """Base contract for a connector that emits normalized events.

    Concrete implementations must use supported platform APIs and must not
    store access tokens in source code or log sensitive credentials.
    """

    name = "generic"

    def __init__(self, on_event: EventCallback) -> None:
        self.on_event = on_event
        self.connected = False

    def connect(self) -> None:
        raise NotImplementedError("Connector has no platform implementation yet")

    def disconnect(self) -> None:
        self.connected = False

    def emit(self, event: dict[str, Any]) -> None:
        """Forward a normalized event to the application callback."""
        if self.connected:
            self.on_event(event)
