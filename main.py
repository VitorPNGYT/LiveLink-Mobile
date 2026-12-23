"""Local demonstration for the LiveLink Mobile event engine."""

import json

from core.event_engine import EventEngine


def main() -> None:
    engine = EventEngine()

    demo_events = [
        {"type": "comment", "username": "ViewerOne", "text": "Olá, live!"},
        {"type": "like", "username": "ViewerTwo"},
        {"type": "gift", "username": "ViewerThree"},
    ]

    for event in demo_events:
        result = engine.process_event(event)
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
