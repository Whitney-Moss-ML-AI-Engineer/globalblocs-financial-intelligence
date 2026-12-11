"""Transparent scenario-weighted portfolio projections; assumptions are not forecasts."""
from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class ReturnScenario:
    name: str
    annual_return: float
    probability: float

def validate_scenarios(scenarios: Iterable[ReturnScenario]) -> list[ReturnScenario]:
    rows = list(scenarios)
    if not rows:
        raise ValueError("At least one return scenario is required.")
    if any(not 0 <= x.probability <= 1 for x in rows):
        raise ValueError("Scenario probabilities must be between 0 and 1.")
    if any(x.annual_return <= -1 for x in rows):
        raise ValueError("Annual return must be greater than -100%.")
    if abs(sum(x.probability for x in rows) - 1.0) > 1e-8:
        raise ValueError("Scenario probabilities must sum to 1.0.")
    return rows

def probability_weighted_return(scenarios: Iterable[ReturnScenario]) -> float:
    return sum(x.probability * x.annual_return for x in validate_scenarios(scenarios))

def project_portfolio(initial_value: float, contribution_amount: float,
                      contributions_per_year: int, contribution_years: int,
                      annual_return: float, horizons: tuple[int, ...] = (1, 3, 5)) -> dict:
    """Monthly compounding; equal contributions at each period end."""
    if initial_value < 0 or contribution_amount < 0:
        raise ValueError("Initial value and contribution amount cannot be negative.")
    if contributions_per_year < 1 or contribution_years < 0:
        raise ValueError("Contribution frequency must be positive and years non-negative.")
    if annual_return <= -1 or any(h < 1 for h in horizons):
        raise ValueError("Invalid annual return or projection horizon.")
    value, result = float(initial_value), {}
    monthly_factor = (1 + annual_return) ** (1 / 12)
    interval = max(1, 12 // contributions_per_year)
    for month in range(1, max(horizons) * 12 + 1):
        value *= monthly_factor
        if month <= contribution_years * 12 and month % interval == 0:
            value += contribution_amount
        if month % 12 == 0 and month // 12 in horizons:
            result[str(month // 12)] = round(value, 2)
    return result

def build_expected_return_projection(initial_value=0.0, contribution_amount=5000.0,
        contributions_per_year=4, contribution_years=1, target_value=75000.0,
        scenarios=None) -> dict:
    # Illustrative test assumptions only. Replace with sourced, validated,
    # asset-class-specific estimates before describing results as forecasts.
    scenarios = scenarios or [
        ReturnScenario("downside", -0.10, 0.25),
        ReturnScenario("base", 0.06, 0.50),
        ReturnScenario("upside", 0.12, 0.25),
    ]
    rows = validate_scenarios(scenarios)
    scenario_results = []
    for s in rows:
        scenario_results.append({
            "scenario": s.name, "annual_return": s.annual_return,
            "probability": s.probability,
            "portfolio_values": project_portfolio(initial_value, contribution_amount,
                contributions_per_year, contribution_years, s.annual_return)
        })
    expected = {h: round(sum(r["probability"] * r["portfolio_values"][h]
                    for r in scenario_results), 2) for h in ("1", "3", "5")}
    return {
        "currency": "USD", "target_value": round(target_value, 2),
        "initial_value": round(initial_value, 2),
        "contribution_amount": round(contribution_amount, 2),
        "contributions_per_year": contributions_per_year,
        "contribution_years": contribution_years,
        "total_planned_contributions": round(contribution_amount * contributions_per_year * contribution_years, 2),
        "invested_principal": round(initial_value + contribution_amount * contributions_per_year * contribution_years, 2),
        "probability_weighted_annual_return": round(probability_weighted_return(rows), 6),
        "expected_portfolio_values": expected,
        "target_gap_at_year_1": round(max(0, target_value - expected["1"]), 2),
        "scenario_results": scenario_results,
        "assumption_note": "Illustrative scenario-weighted estimate, not a prediction or guarantee. No deposits after the stated contribution period are assumed."
    }
