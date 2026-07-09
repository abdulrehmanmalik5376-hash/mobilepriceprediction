from fastapi import FastAPI
from backend.routes.predict import router

app = FastAPI(
    title="Mobile Price Prediction API",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Mobile Price Prediction API"
    }

@app.get("/health")
def health():
    return {
        "status": "API is Running"
    }