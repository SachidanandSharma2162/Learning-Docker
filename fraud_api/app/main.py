from fastapi import FastAPI

from app.schemas import FraudRequest
from app.predictor import FraudPredictor

app = FastAPI(
    title="Fraud Detection API",
    version="1.0.0"
)

predictor = FraudPredictor()


@app.get("/")
def home():
    return {
        "message": "Fraud Detection API is running"
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: FraudRequest):

    result = predictor.predict(
        age=data.age,
        income=data.income,
        loan=data.loan
    )

    return result