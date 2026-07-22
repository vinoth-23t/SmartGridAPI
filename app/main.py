from fastapi import FastAPI

app = FastAPI(
    title="Smart Grid Load Balancing & Forecasting API",
    description="""
This API collects smart meter telemetry,
stores power readings,
and monitors grid stability.
""",
    version="1.0.0",
    contact={
        "name": "Vinoth",
        "email": "vinoth@example.com"
    },
    license_info={
        "name": "MIT"
    }
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Smart Grid Load Balancing API"
    }