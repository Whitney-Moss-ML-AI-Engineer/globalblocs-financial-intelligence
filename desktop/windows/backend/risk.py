from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Position:
    symbol: str
    market_value: float

def analyze_concentration(positions: Iterable[Position]) -> dict:
    """Deterministic, read-only concentration metrics from supplied market values."""
    rows = list(positions)
    if not rows:
        return {"total_market_value": 0.0, "weights": [], "hhi": 0.0,
                "effective_number_of_holdings": 0.0, "flags": ["No positions supplied"]}
    if any(p.market_value < 0 for p in rows):
        raise ValueError("Short/negative market values are not supported in this starter.")
    total = sum(p.market_value for p in rows)
    if total <= 0:
        raise ValueError("Total market value must be greater than zero.")
    weights = [{"symbol": p.symbol.upper(), "weight": p.market_value / total}
               for p in rows if p.market_value > 0]
    hhi = sum(item["weight"] ** 2 for item in weights)
    flags = []
    if any(item["weight"] >= 0.25 for item in weights):
        flags.append("At least one position is 25% or more of the portfolio")
    if hhi >= 0.25:
        flags.append("High single-name concentration (HHI >= 0.25)")
    return {
        "total_market_value": round(total, 2),
        "weights": weights,
        "hhi": round(hhi, 6),
        "effective_number_of_holdings": round(1 / hhi, 2) if hhi else 0.0,
        "flags": flags
    }
