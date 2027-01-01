"""Intent routing and support response generation."""
from __future__ import annotations
from dataclasses import dataclass
INTENTS={"billing":("invoice","charge","refund","payment"),"technical":("error","bug","login","crash"),"account":("password","profile","account"),"shipping":("delivery","tracking","shipment")}
@dataclass
class TicketDecision:
    intent:str; priority:str; team:str; response:str; escalate:bool
def classify(message:str)->str:
    low=message.lower(); scores={k:sum(w in low for w in words) for k,words in INTENTS.items()}
    best=max(scores,key=scores.get); return best if scores[best] else "general"
def handle(message:str)->TicketDecision:
    intent=classify(message); low=message.lower()
    urgent=any(w in low for w in ("urgent","down","cannot access","fraud"))
    priority="high" if urgent else "normal"; escalate=urgent or intent=="general"
    team={"billing":"Finance Support","technical":"Technical Support","account":"Account Support","shipping":"Logistics"}.get(intent,"Human Support")
    response=f"Thanks for contacting us. Your {intent} request has been routed to {team}."
    if escalate: response+=" A specialist will review it shortly."
    return TicketDecision(intent,priority,team,response,escalate)
