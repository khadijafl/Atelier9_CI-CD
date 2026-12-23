"""Réentraîne le pipeline HousePrice_AI sans serveur MLflow (utile sur Colab)."""
from pathlib import Path
import json

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw" / "house_prices.csv"
MODEL_DIR = ROOT / "models"
METRICS_DIR = ROOT / "metrics"

NUMERIC = ["area_m2", "bedrooms", "bathrooms", "age_years", "distance_center_km"]
CATEGORICAL = ["neighborhood"]


def train(data_path: Path = DATA, model_path: Path | None = None) -> dict:
    model_path = model_path or (MODEL_DIR / "model.joblib")
    df = pd.read_csv(data_path)
    X = df.drop(columns=["price_mad"])
    y = df["price_mad"]

    preprocessor = ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]), NUMERIC),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]), CATEGORICAL),
    ])
    # params.yaml de l'atelier 7 : model_type = linear
    model = Pipeline([("preprocessor", preprocessor), ("regressor", LinearRegression())])
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    metrics = {
        "mae_mad": round(float(mean_absolute_error(y_test, pred)), 2),
        "rmse_mad": round(float(mean_squared_error(y_test, pred) ** 0.5), 2),
        "r2": round(float(r2_score(y_test, pred)), 4),
        "model_type": "linear",
    }
    model_path.parent.mkdir(parents=True, exist_ok=True)
    METRICS_DIR.mkdir(exist_ok=True)
    joblib.dump(model, model_path)
    (METRICS_DIR / "metrics.json").write_text(
        json.dumps(metrics, indent=4), encoding="utf-8"
    )
    return metrics


if __name__ == "__main__":
    print(json.dumps(train(), indent=4))
