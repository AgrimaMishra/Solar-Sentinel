# src/inference/risk.py

from src.settings import CONFIG


BEST_THRESHOLD = CONFIG["model"]["threshold"]


def classify_risk(probability):
    """
    Convert prediction probability into a risk category.
    """

    if probability >= 0.95:
        return "Critical"

    elif probability >= 0.80:
        return "High"

    elif probability >= 0.60:
        return "Moderate"

    elif probability >= 0.30:
        return "Low"

    else:
        return "Very Low"
