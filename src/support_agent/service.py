"""Service layer: batch ticket triage with SLA targets and queue summary."""
from __future__ import annotations
from collections import Counter
from dataclasses import asdict
from typing import Any
from .core import INTENTS, handle
from .logging_config import get_logger

logger = get_logger(__name__)
SLA_HOURS = {"high": 4, "normal": 24}

class ValidationError(ValueError):
    """Raised when a request payload fails validation."""

def _confidence(message: str, intent: str) -> float:
    words = INTENTS.get(intent, ())
    if not words:
        return 0.0
    hits = sum(word in message.lower() for word in words)
    return round(min(hits / 2, 1.0), 2)

def triage_messages(messages: list[str]) -> dict[str, Any]:
    if not isinstance(messages, list) or not messages:
        raise ValidationError("messages must be a non-empty array")
    tickets = []
    for index, message in enumerate(messages):
        if not isinstance(message, str) or not message.strip():
            raise ValidationError(f"messages[{index}] must be a non-empty string")
        decision = handle(message)
        tickets.append({**asdict(decision), "message": message,
                        "confidence": _confidence(message, decision.intent),
                        "sla_hours": SLA_HOURS[decision.priority]})
    summary = {
        "tickets": len(tickets),
        "escalated": sum(t["escalate"] for t in tickets),
        "by_intent": dict(sorted(Counter(t["intent"] for t in tickets).items())),
        "by_priority": dict(sorted(Counter(t["priority"] for t in tickets).items())),
        "results": tickets,
    }
    logger.info("triage_complete", extra={"tickets": len(tickets), "escalated": summary["escalated"]})
    return summary

def run_payload(payload: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValidationError("payload must be a JSON object")
    return triage_messages(payload.get("messages", []))
