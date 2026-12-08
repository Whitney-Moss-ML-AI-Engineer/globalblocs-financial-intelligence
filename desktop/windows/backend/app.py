import os
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn
from risk import Position, analyze_concentration

app = FastAPI(title="GlobalBLOCS Investment Intelligence API", version="0.2.0")

class PositionInput(BaseModel):
    symbol: str = Field(min_length=1, max_length=16)
    market_value: float = Field(ge=0)

class PortfolioInput(BaseModel):
    positions: List[PositionInput]

@app.get("/health")
def health():
    return {"status": "ok", "mode": "read-only"}

@app.get("/api/v1/dashboard")
def dashboard():
    return {
        "active_models": 0,
        "portfolio_value_label": "Not connected",
        "message": "The local research engine is running. Configure approved market-data sources before research workflows.",
        "data_status": "Brokerage integration is not configured; this application cannot place orders.",
        "capabilities": ["source_registry", "research_rag", "risk_analytics"]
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
