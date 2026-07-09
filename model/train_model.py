import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

# Load dataset
df = pd.read_csv("dataset/mobile_prices.csv")

# Create Label Encoders
encoders = {}

categorical_columns = [
    "brand",
    "model",
    "condition",
    "pta_status",
    "jailbreak"
]

for col in categorical_columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# Features
X = df.drop("price", axis=1)

# Target
y = df["price"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Accuracy
r2 = r2_score(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)

print("="*50)
print("Model Trained Successfully")
print("="*50)
print(f"R2 Score : {r2:.4f}")
print(f"MAE      : {mae:.2f}")
print("="*50)

# Save Model
joblib.dump(model, "backend/models/model.pkl")

# Save Encoders
joblib.dump(encoders, "backend/preprocessing/encoder.pkl")

print("Model Saved Successfully")
print("Encoders Saved Successfully")