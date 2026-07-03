# src/inference/predictor.py

import pandas as pd

from src.settings import CONFIG
from src.inference.load_model import (
    get_model,
    get_feature_columns
)

from src.inference.risk import (
    classify_risk,
    BEST_THRESHOLD
)


def predict(features_df):
    """
    Make prediction using engineered features.
    """

    model = get_model()

    feature_columns = get_feature_columns()

    # Keep only the columns used during training
    X = features_df[feature_columns]

    # Probability of flare
    probability = model.predict_proba(X)[0][1]

    # Binary prediction
    prediction = int(probability >= BEST_THRESHOLD)

    # Risk category
    risk = classify_risk(probability)

    model_config = CONFIG["model"]

    return {
        "probability": float(probability),
        "probability_percent": round(float(probability) * 100, 2),
        "prediction": prediction,
        "risk": risk,
        "model": model_config["name"],
        "payload": model_config["payload"],
        "threshold": round(float(model_config["threshold"]) * 100, 2),
        "prediction_window": model_config["prediction_window"],
        "roc_auc": model_config["roc_auc"],
        "status": "ONLINE"
    }
