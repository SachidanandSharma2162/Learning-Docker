from pathlib import Path
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression

# Very small demo dataset for the project
X = np.array([
    [22, 25000, 15000],
    [25, 30000, 12000],
    [28, 65000, 10000],
    [30, 70000, 8000],
    [35, 90000, 5000],
    [40, 120000, 3000],
    [45, 150000, 2000],
    [50, 180000, 1000],
    [27, 40000, 20000],
    [32, 50000, 18000],
    [38, 80000, 7000],
    [42, 100000, 4000],
])

y = np.array([
    1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0
])  # 1 = Fraud, 0 = Not Fraud

model = LogisticRegression()
model.fit(X, y)

output_path = Path(__file__).resolve().parent / "model.pkl"
joblib.dump(model, output_path)

print(f"Saved model to: {output_path}")