# util/model_util.py
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import joblib
import os

def train_and_save_model():
    """Trains a RandomForestRegressor and saves evaluation metadata."""
    years = list(range(1980, 2026))
    data = {
        "Year": years,
        "CO2": [340 + (y-1980)*2.3 for y in years],
        "Sea": [5.0 + (y-1980)*0.11 for y in years],
        "Temperature": [14.0 + (y-1980)*0.024 for y in years]
    }
    df = pd.DataFrame(data)
    
    X = df[["Year", "CO2", "Sea"]]
    y = df["Temperature"]
    
    model = RandomForestRegressor(n_estimators=200, max_depth=10, random_state=42)
    model.fit(X, y)
    
    # Accuracy evaluation matrix calculate karna
    predictions = model.predict(X)
    r2_accuracy = r2_score(y, predictions) * 100  # Percentage mein convert kiya
    
    # Feature importance extraction (Data Science Proof)
    importances = model.feature_importances_
    meta_data = {
        "model": model,
        "r2_score": r2_accuracy,
        "feature_importances": {
            "Year": float(importances[0]),
            "CO2": float(importances[1]),
            "Sea Level": float(importances[2])
        }
    }
    
    os.makedirs("model", exist_ok=True)
    joblib.dump(meta_data, "model/model.pkl")

def predict_temperature(year, co2, sea):
    """Loads serialized model dictionary metadata and infers target vectors."""
    model_path = "model/model.pkl"
    if not os.path.exists(model_path):
        train_and_save_model()
        
    meta_data = joblib.load(model_path)
    model = meta_data["model"]
    
    input_data = pd.DataFrame([[year, co2, sea]], columns=["Year", "CO2", "Sea"])
    prediction = model.predict(input_data)
    
    # Hum prediction ke saath dashboard display ke liye metadata bhi return karenge
    return float(prediction[0]), meta_data["r2_score"], meta_data["feature_importances"]