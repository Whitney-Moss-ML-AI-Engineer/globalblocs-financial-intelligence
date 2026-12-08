import os
from fastapi import FastAPI
import uvicorn

app = FastAPI(title="GlobalBLOCS Investment Intelligence API",version="0.1.0")

@app.get("/health")
def health():
    return {"status":"ok","mode":"read-only"}

@app.get("/api/v1/dashboard")
def dashboard():
    return {
        "active_models":0,
        "portfolio_value_label":"Not connected",
        "message":"The local research engine is running. Configure approved market-data sources before starting research workflows.",
        "data_status":"Brokerage integration is not configured; this application cannot place orders.",
        "capabilities":["source_registry","research_rag","risk_analytics"]
    }

if __name__=="__main__":
    uvicorn.run(app,host=os.getenv("GB_HOST","127.0.0.1"),port=int(os.getenv("GB_PORT","8765")),log_level="warning")