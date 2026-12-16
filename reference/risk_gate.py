"""Reconstructed paper-only risk gate. No broker or live execution."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Quote:
    bid: float
    ask: float
    timestamp: float

def risk_gate(quote, now, quantity, cash, max_age=5, max_exposure=0.1):
    values = (quote.bid, quote.ask, quote.timestamp, now, quantity, cash, max_age, max_exposure)
    if not all(isfinite(x) for x in values):
        return False, "Invalid numeric input"
    if not 0 < quote.bid <= quote.ask or not 0 <= now - quote.timestamp <= max_age:
        return False, "Invalid or stale quote"
    if quantity <= 0 or cash <= 0 or not 0 < max_exposure <= 1:
        return False, "Invalid account or order"
    if quantity * quote.ask > cash * max_exposure:
        return False, "Exposure limit exceeded"
    return True, "Paper order eligible"

if __name__ == "__main__":
    print(risk_gate(Quote(100, 101, 99), 100, 1, 2000))
