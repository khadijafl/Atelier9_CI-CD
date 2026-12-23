# HousePrice AI — Atelier 9 (CI/CD)

Projet des ateliers 7 et 8, plus les contrôles de l'atelier 9.

## Fichier exécutable

Double-cliquez sur `EXECUTER_ATELIER9.bat`.

Il :
1. crée `.venv` si besoin ;
2. installe les dépendances ;
3. lance Ruff puis Pytest (faux LLM, sans Ollama) ;
4. démarre l'API sur http://127.0.0.1:8000/docs

## Commandes manuelles

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest -v
python -m ruff check app tests
python -m uvicorn app.api:app --port 8000
```

L'évaluation du vrai LLM (`python -m app.evaluate`) nécessite Ollama et `qwen2.5:1.5b`.
