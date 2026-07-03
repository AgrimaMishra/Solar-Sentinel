import pandas as pd
import joblib

from xgboost import XGBClassifier

from sklearn.model_selection import RandomizedSearchCV
from sklearn.metrics import f1_score

# ==========================
# LOAD DATA
# ==========================

X_train = pd.read_csv(
    "data/splits/X_train_smote.csv"
)

X_test = pd.read_csv(
    "data/splits/X_test.csv"
)

y_train = pd.read_csv(
    "data/splits/y_train_smote.csv"
).squeeze()

y_test = pd.read_csv(
    "data/splits/y_test.csv"
).squeeze()

print("Training Shape:")
print(X_train.shape)

print("\nTesting Shape:")
print(X_test.shape)

# ==========================
# MODEL
# ==========================

xgb = XGBClassifier(
    random_state=42,
    eval_metric="logloss",
    tree_method="hist"
)

# ==========================
# PARAMETER SPACE
# ==========================

param_grid = {

    "n_estimators": [200,300,400,500],

    "max_depth": [4,5,6,7,8],

    "learning_rate": [0.01,0.03,0.05,0.1],

    "subsample": [0.6,0.8,1.0],

    "colsample_bytree": [0.6,0.8,1.0],

    "min_child_weight": [1,3,5,7],

    "gamma": [0,0.1,0.3,0.5],

    "reg_alpha": [0,0.1,0.5,1],

    "reg_lambda": [1,2,5]

}

# ==========================
# RANDOM SEARCH
# ==========================

search = RandomizedSearchCV(

    estimator=xgb,

    param_distributions=param_grid,

    n_iter=25,

    scoring="f1",

    cv=3,

    verbose=2,

    random_state=42,

    n_jobs=-1

)

search.fit(
    X_train,
    y_train
)

print("\nBest Parameters:")
print(search.best_params_)

print("\nBest CV F1:")
print(search.best_score_)

import json

feature_columns = X_train.columns.tolist()

with open("data/models/feature_columns.json", "w") as f:
    json.dump(feature_columns, f)


# ==========================
# BEST MODEL
# ==========================

best_model = search.best_estimator_

importance_df = pd.DataFrame({
    "feature": X_train.columns,
    "importance": best_model.feature_importances_
})

importance_df = importance_df.sort_values(
    by="importance",
    ascending=False
)

importance_df.to_csv(
    "data/models/feature_importance.csv",
    index=False
)

joblib.dump(
    best_model,
    "data/models/xgboost_best.pkl"
)

print("\nBest model saved.")