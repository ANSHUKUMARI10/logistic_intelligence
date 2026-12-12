

@echo off
cd /d "%~dp0"

echo Starting Logistics Intelligence...

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Python virtual environment not found.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" -m streamlit run app.py

pause

