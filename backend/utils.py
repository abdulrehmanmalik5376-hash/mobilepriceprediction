import joblib
import pandas as pd

# Load trained model
model = joblib.load("backend/models/model.pkl")

# Load encoders
encoders = joblib.load("backend/preprocessing/encoder.pkl")


def predict_mobile_price(data):

    input_data = {
        "brand": data.brand,
        "model": data.model,
        "storage": data.storage,
        "ram": data.ram,
        "battery_health": data.battery_health,
        "condition": data.condition,
        "pta_status": data.pta_status,
        "jailbreak": data.jailbreak
    }

    df = pd.DataFrame([input_data])

    categorical_columns = [
        "brand",
        "model",
        "condition",
        "pta_status",
        "jailbreak"
    ]

    for col in categorical_columns:
        df[col] = encoders[col].transform(df[col])

    prediction = model.predict(df)[0]

    return round(prediction, 2)