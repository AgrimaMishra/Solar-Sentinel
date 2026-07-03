from functools import lru_cache
import joblib
import json

from src.settings import project_path


@lru_cache(maxsize=1)
def get_model():
    return joblib.load(project_path("model"))


@lru_cache(maxsize=1)
def get_feature_columns():
    with project_path("feature_columns").open("r", encoding="utf-8") as f:
        return json.load(f)
