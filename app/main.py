from fastapi import FastAPI

app = FastAPI(
    title="Smart Grid Load Balancing & Forecasting API",
    description="Backend API for Smart Grid telemetry ingestion and load balancing.",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Smart Grid Load Balancing API"
    }