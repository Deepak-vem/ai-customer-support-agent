"""AI Customer Support Agent."""
from .core import INTENTS, TicketDecision, classify, handle

__version__ = "1.0.0"
__all__ = ["INTENTS", "TicketDecision", "classify", "handle", "__version__"]
