from pathlib import Path

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config.yaml"


DEFAULT_CONFIG = {
    "api": {
        "host": "127.0.0.1",
        "port": 8000,
        "cors_origins": ["*"],
    },
    "paths": {
        "features": "data/features/sample_features.csv",
        "feature_importance": "data/models/feature_importance.csv",
        "model": "data/models/xgboost_best.pkl",
        "feature_columns": "data/models/feature_columns.json",
    },
    "model": {
        "name": "XGBoost",
        "payload": "SoLEXS + HEL1OS",
        "prediction_window": "5 Minutes",
        "threshold": 0.95,
        "roc_auc": 96.95,
    },
}


def _deep_merge(base, overrides):
    result = dict(base)

    for key, value in (overrides or {}).items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value

    return result


def load_config():
    if not CONFIG_PATH.exists() or CONFIG_PATH.stat().st_size == 0:
        return DEFAULT_CONFIG

    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        config = yaml.safe_load(f) or {}

    return _deep_merge(DEFAULT_CONFIG, config)


CONFIG = load_config()


def project_path(path_key):
    relative_path = CONFIG["paths"][path_key]
    return PROJECT_ROOT / relative_path
