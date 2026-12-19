@echo off
echo ====================================================================
echo AI-Powered Internship Finder & Eligibility System - Setup and Run
echo ====================================================================

where py >nul 2>nul
if %errorlevel% neq 0 (
    where python >nul 2>nul
    if %errorlevel% neq 0 (
        echo ERROR: Python is not installed or not in PATH.
        pause
        exit /b 1
    )
    set PY_CMD=python
) else (
    set PY_CMD=py -3.11
)

if not exist "venv" (
    echo Creating virtual environment...
    %PY_CMD% -m venv venv
)

call venv\Scripts\activate.bat

echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo Training eligibility model...
python train_model.py

echo Starting Streamlit application...
python -m streamlit run app.py

pause