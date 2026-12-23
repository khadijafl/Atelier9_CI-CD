@echo off
setlocal
cd /d "%~dp0"
title HousePrice AI - Atelier 9

echo ============================================
echo  HousePrice AI - Atelier 9 (CI/CD)
echo ============================================
echo.

where python >nul 2>&1
if errorlevel 1 (
  echo Python est introuvable. Installez Python puis relancez ce fichier.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Creation de l'environnement virtuel...
  python -m venv .venv
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
python -m pip install -r requirements-ci.txt
python -m pip install -r requirements-api.txt

echo.
echo --- Ruff ---
python -m ruff check app tests

echo.
echo --- Pytest (faux LLM, sans Ollama) ---
python -m pytest -v
if errorlevel 1 (
  echo.
  echo Des tests ont echoue.
  pause
  exit /b 1
)

echo.
echo --- API FastAPI ---
echo Ouverture de http://127.0.0.1:8000/docs
start "" "http://127.0.0.1:8000/docs"
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000

pause
