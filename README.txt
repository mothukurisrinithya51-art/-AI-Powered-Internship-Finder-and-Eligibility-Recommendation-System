AI-POWERED INTERNSHIP FINDER AND ELIGIBILITY RECOMMENDATION SYSTEM
==================================================================

1. Prerequisites
   - Python 3.11 installed
   - Visual Studio Code

2. Quick Start (Windows / VS Code Terminal)
   .\setup.bat

3. Manual Commands
   py -3.11 -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   python train_model.py
   python -m streamlit run app.py

4. Files
   - app.py           : Streamlit UI, skill matching, and recommendation ranking
   - train_model.py   : Trains RandomForestClassifier and saves eligibility_model.pkl
   - requirements.txt : Python package dependencies
   - setup.bat        : Automated environment setup, training, and launch script
   - README.txt       : Setup and usage guide