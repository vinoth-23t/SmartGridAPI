from fastapi import FastAPI
from app.routers import meter

app = FastAPI(
    title="Smart Grid Load Balancing & Forecasting API",
    description="""
This API collects smart meter telemetry,
stores power readings,
and monitors grid stability.
""",
    version="1.0.0"
)

app.include_router(meter.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Smart Grid Load Balancing API"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "server": "running",
        "version": "1.0.0"
    }