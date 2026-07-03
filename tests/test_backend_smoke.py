import unittest

import pandas as pd

from backend.routes import load_feature_data, load_feature_importance
from src.inference.load_model import get_feature_columns, get_model
from src.inference.predictor import predict
from src.settings import CONFIG, PROJECT_ROOT, project_path


class BackendSmokeTests(unittest.TestCase):
    def test_configured_paths_exist(self):
        self.assertTrue(PROJECT_ROOT.exists())
        self.assertTrue(project_path("features").exists())
        self.assertTrue(project_path("feature_importance").exists())
        self.assertTrue(project_path("model").exists())
        self.assertTrue(project_path("feature_columns").exists())

    def test_model_and_feature_columns_load(self):
        model = get_model()
        feature_columns = get_feature_columns()

        self.assertTrue(hasattr(model, "predict_proba"))
        self.assertGreater(len(feature_columns), 0)

    def test_prediction_contract(self):
        feature_columns = get_feature_columns()
        latest = pd.read_csv(
            project_path("features"),
            usecols=["Timestamp", "Current_Flare", "Future_Flare_5min", *feature_columns],
        ).tail(1)

        result = predict(latest)

        self.assertIn("probability", result)
        self.assertIn("probability_percent", result)
        self.assertIn("prediction", result)
        self.assertIn("risk", result)
        self.assertEqual(result["model"], CONFIG["model"]["name"])
        self.assertEqual(result["status"], "ONLINE")

    def test_api_data_loaders(self):
        features = load_feature_data()
        importance = load_feature_importance()

        self.assertGreater(len(features), 0)
        self.assertGreater(len(importance), 0)
        self.assertIn("Soft_Xray_Counts", features.columns)
        self.assertIn("feature", importance.columns)


if __name__ == "__main__":
    unittest.main()
