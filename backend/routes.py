from functools import lru_cache

from fastapi import APIRouter, HTTPException
import pandas as pd

from src.inference.predictor import predict
from src.settings import project_path

router = APIRouter()


@lru_cache(maxsize=1)
def load_feature_data():
    return pd.read_csv(project_path("features"))


@lru_cache(maxsize=1)
def load_feature_importance():
    return pd.read_csv(project_path("feature_importance"))


def api_error(message, error):
    raise HTTPException(
        status_code=500,
        detail={
            "message": message,
            "error": str(error),
        },
    ) from error


@router.get("/")
def home():
    return {
        "message": "Solar Sentinel API is running!"
    }


@router.get("/predict")
def make_prediction():
    try:
        df = load_feature_data()

        latest = df.tail(1)

        result = predict(latest)

        return result
    except Exception as e:
        api_error("Prediction failed. Check model and feature artifacts.", e)


@router.get("/solar-data")
def get_solar_data():
    try:
        df = load_feature_data()

        latest_rows = df.tail(50)

        chart_data = []

        for _, row in latest_rows.iterrows():

            chart_data.append({
                "time": str(row["Timestamp"]) if "Timestamp" in row else "",
                "soft_xray": float(row["Soft_Xray_Counts"]),
                "hard_xray": float(row["Hard_Xray_Count_Rate"])
            })

        return chart_data
    except Exception as e:
        api_error("Solar chart data failed to load.", e)


@router.get("/feature-importance")
def get_feature_importance():
    try:
        df = load_feature_importance()

        top_features = df.head(10)

        return top_features.to_dict(orient="records")
    except Exception as e:
        api_error("Feature importance failed to load.", e)
