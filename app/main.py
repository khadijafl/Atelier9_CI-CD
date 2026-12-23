"""Chaîne complète : phrase -> LLM -> Pydantic -> modèle HousePrice_AI."""
from pathlib import Path

import joblib
import pandas as pd

from app.nlp import extract_features
from app.rules import REQUIRED_FIELDS, missing_fields

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "model.joblib"


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Modèle introuvable : {MODEL_PATH}. Relancez l'entraînement de l'atelier 7."
        )
    return joblib.load(MODEL_PATH)


def predict_price(model, values: dict) -> float:
    frame = pd.DataFrame([values], columns=REQUIRED_FIELDS)
    return float(model.predict(frame)[0])


def traiter_message(message: str, model=None) -> dict:
    """Traite une description. Ne prédit que si tous les champs sont présents et valides."""
    model = model or load_model()
    features = extract_features(message)
    values = features.model_dump()
    problems = missing_fields(values)
    result = {
        "message": message,
        "features": values,
        "problems": problems,
        "prediction_mad": None,
    }
    if not problems:
        result["prediction_mad"] = predict_price(model, values)
    return result


def main():
    message = input("Décrivez le logement : ")
    try:
        model = load_model()
        result = traiter_message(message, model=model)
        print("\nCaractéristiques extraites et validées :")
        print(result["features"])

        if result["problems"]:
            print("\nInformations manquantes :", ", ".join(result["problems"]))
            print("Complétez la description avant la prédiction.")
            return

        print(f"\nPrix estimé : {result['prediction_mad']:,.2f} MAD")
        print("(Prédiction du modèle ML HousePrice_AI, pas du LLM.)")
    except Exception as error:
        print("\nImpossible de traiter la demande :", error)


if __name__ == "__main__":
    main()
