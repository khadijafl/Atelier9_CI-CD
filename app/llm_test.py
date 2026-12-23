"""Étape 1 : premier appel HTTP au LLM local via Ollama."""
import requests

url = "http://localhost:11434/api/chat"
payload = {
    "model": "qwen2.5:1.5b",
    "messages": [
        {
            "role": "user",
            "content": "Explique en une phrase ce qu'est un logement immobilier.",
        }
    ],
    "stream": False,
}

if __name__ == "__main__":
    try:
        response = requests.post(url, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        print(result["message"]["content"])
    except requests.exceptions.ConnectionError:
        print("Ollama est injoignable. Démarrez-le puis réessayez (http://localhost:11434).")
    except requests.exceptions.RequestException as error:
        print("Erreur lors de l'appel à Ollama :", error)
