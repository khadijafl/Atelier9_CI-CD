"""Extraction des caractéristiques d'un logement avec un LLM local (Ollama)."""
from __future__ import annotations

import json
import os
import re

import requests
from pydantic import ValidationError

from app.schemas import HouseFeatures

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")


def _clean_json_text(raw: str) -> str:
    """Retire d'éventuelles balises Markdown autour du JSON."""
    text = raw.strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", text, flags=re.DOTALL | re.IGNORECASE)
    if fenced:
        return fenced.group(1).strip()
    return text


def extract_raw_features(message: str, temperature: float = 0.0) -> str:
    """Demande au LLM un JSON. N'invente pas les champs absents (null)."""
    prompt = f"""
Tu es un assistant immobilier.
Extrais uniquement les informations présentes dans le message.
Retourne uniquement un JSON avec les champs :
area_m2, bedrooms, bathrooms, age_years, distance_center_km, neighborhood.
Règles :
- N'invente aucune valeur.
- Si une information manque, indique null.
- area_m2, age_years et distance_center_km sont des nombres.
- bedrooms et bathrooms sont des entiers.
- neighborhood est le nom du quartier (ex. Maarif, Centre, Ain Sebaa, Sidi Maarouf), pas la ville.
Message : {message}
"""
    payload = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "format": "json",
        "options": {"temperature": temperature},
    }
    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    content = response.json()["message"]["content"]
    return _clean_json_text(content)


def extract_features(message: str) -> HouseFeatures:
    """Extrait puis valide les caractéristiques avec Pydantic."""
    raw = extract_raw_features(message)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValidationError.from_exception_data(
            "HouseFeatures",
            [
                {
                    "type": "json_invalid",
                    "loc": (),
                    "msg": "JSON invalide",
                    "input": raw,
                    "ctx": {"error": str(error)},
                }
            ],
        ) from error
    return HouseFeatures.model_validate(data)


if __name__ == "__main__":
    text = (
        "Maison à Maarif de 120 m2, 3 chambres, 2 salles de bain, "
        "10 ans, à 5.5 km du centre."
    )
    print(extract_raw_features(text))
    print(extract_features(text))
