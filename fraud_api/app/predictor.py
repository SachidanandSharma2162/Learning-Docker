from pathlib import Path
import joblib
import numpy as np


class FraudPredictor:
    def __init__(self):
        model_path = Path(__file__).resolve().parents[1] / "model" / "model.pkl"
        self.model = joblib.load(model_path)

    def predict(self, age: int, income: float, loan: float):
        try:
            features = np.array([[age, income, loan]])
            pred = self.model.predict(features)[0]

            confidence = 0.0
            if hasattr(self.model, "predict_proba"):
                prob = self.model.predict_proba(features)[0]
                confidence = float(max(prob))

            label = "Fraud" if pred == 1 else "Not Fraud"

            return {
                "prediction": label,
                "confidence": round(confidence, 2),
            }

        except Exception as e:
            return {
                "error": "Prediction failed",
                "details": str(e)
            }