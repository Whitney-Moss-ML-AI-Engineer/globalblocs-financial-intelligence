import os
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn
from risk import Position, analyze_concentration
from expected_return import ReturnScenario, build_expected_return_projection
from probability_models import distribution_catalog, evaluate_distribution
from bayesian_models import beta_binomial_update, normal_inverse_gamma_update

app = FastAPI(title="GlobalBLOCS Investment Intelligence API", version="0.5.0")

class PositionInput(BaseModel):
    symbol: str = Field(min_length=1, max_length=16)
    market_value: float = Field(ge=0)

class PortfolioInput(BaseModel):
    positions: List[PositionInput]

class ScenarioInput(BaseModel):
    name: str = Field(min_length=1, max_length=32)
    annual_return: float = Field(gt=-1, le=5)
    probability: float = Field(ge=0, le=1)

class ProjectionInput(BaseModel):
    initial_value: float = Field(default=0, ge=0)
    contribution_amount: float = Field(default=5000, ge=0)
    contributions_per_year: int = Field(default=4, ge=1, le=12)
    contribution_years: int = Field(default=1, ge=0, le=50)
    target_value: float = Field(default=75000, gt=0)
    scenarios: List[ScenarioInput] = Field(default_factory=lambda: [
        ScenarioInput(name="downside", annual_return=-0.10, probability=0.25),
        ScenarioInput(name="base", annual_return=0.06, probability=0.50),
        ScenarioInput(name="upside", annual_return=0.12, probability=0.25),
    ])

class BetaBinomialInput(BaseModel):
    prior_alpha: float = Field(default=2.0, gt=0)
    prior_beta: float = Field(default=2.0, gt=0)
    successes: int = Field(default=0, ge=0)
    failures: int = Field(default=0, ge=0)
    threshold: float = Field(default=0.5, ge=0, le=1)

class BayesianReturnInput(BaseModel):
    observations: List[float] = Field(min_length=2, max_length=5000)
    prior_mu: float = 0.0
    prior_kappa: float = Field(default=0.01, gt=0)
    prior_alpha: float = Field(default=2.5, gt=0)
    prior_beta: float = Field(default=0.0004, gt=0)
    hurdle_return: float = 0.0

class DistributionInput(BaseModel):
    distribution: str = Field(min_length=1, max_length=32)
    shape_args: List[float] = Field(default_factory=list, max_length=4)
    loc: float = 0.0
    scale: float = Field(default=1.0, gt=0)
    x_values: List[float] = Field(default_factory=list, max_length=250)
    probabilities: List[float] = Field(default_factory=list, max_length=250)

@app.get("/health")
def health():
    return {"status": "ok", "mode": "read-only"}

@app.get("/api/v1/dashboard")
def dashboard():
    return {
        "active_models": 2,
        "portfolio_value_label": "Not connected",
        "message": "Local research engine running. Configure approved market-data sources before investment research.",
        "data_status": "Brokerage integration is not configured; this application cannot place orders.",
        "capabilities": ["source_registry", "research_rag", "risk_analytics", "expected_return_projection",
            "daily_selection_inbox", "probability_distribution_lab", "mathematical_model_catalog", "statistical_model_catalog", "bayesian_inference", "bayesian_return_forecasting"]
    }

@app.post("/api/v1/expected-return/projection")
def expected_return_projection(payload: ProjectionInput):
    try:
        scenarios = [ReturnScenario(s.name, s.annual_return, s.probability) for s in payload.scenarios]
        return build_expected_return_projection(
            initial_value=payload.initial_value, contribution_amount=payload.contribution_amount,
            contributions_per_year=payload.contributions_per_year, contribution_years=payload.contribution_years,
            target_value=payload.target_value, scenarios=scenarios)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/bayesian/beta-binomial")
def bayesian_beta_binomial(payload: BetaBinomialInput):
    try:
        return beta_binomial_update(payload.prior_alpha, payload.prior_beta,
                                    payload.successes, payload.failures, payload.threshold)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.post("/api/v1/bayesian/return-update")
def bayesian_return_update(payload: BayesianReturnInput):
    try:
        return normal_inverse_gamma_update(payload.observations, payload.prior_mu,
            payload.prior_kappa, payload.prior_alpha, payload.prior_beta, payload.hurdle_return)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.get("/api/v1/probability-distributions/catalog")
def probability_distribution_catalog():
    return distribution_catalog()

@app.post("/api/v1/probability-distributions/evaluate")
def probability_distribution_evaluate(payload: DistributionInput):
    try:
        return evaluate_distribution(payload.distribution, payload.shape_args, payload.loc,
                                     payload.scale, payload.x_values, payload.probabilities)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

@app.get("/api/v1/daily-brief")
def daily_brief():
    return {
        "status": "market_data_not_connected", "generated_at": None, "opportunities": [],
        "message": "No investment candidates are published until licensed market data, model validation and source timestamps are available.",
        "asset_classes": ["equities_and_global_exchanges", "treasury_and_sovereign_debt",
            "municipal_securities", "corporate_credit", "foreign_exchange", "money_markets",
            "commodities", "derivatives_and_alternatives"],
        "mobile_push": "not_configured"
    }

@app.post("/api/v1/portfolio/concentration")
def portfolio_concentration(payload: PortfolioInput):
    try:
        positions = [Position(symbol=p.symbol, market_value=p.market_value) for p in payload.positions]
        return analyze_concentration(positions)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("GB_HOST", "127.0.0.1"),
                port=int(os.getenv("GB_PORT", "8765")), log_level="warning")
