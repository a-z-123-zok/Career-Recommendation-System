# Career Compass - AI-Based Career Recommendation System

A Streamlit web app that recommends careers to students using a **rule-based scoring system**
(it is not a trained AI model).

## Objectives
- Help students match subjects, skills and interests to careers
- Practise Python lists, dictionaries, loops, functions and SQLite

## Features
- Home dashboard, sidebar navigation, step-by-step instructions
- Assessment form with validation
- Top 3 ranked careers (score, description, skills, subjects, future scope) from 10 careers
- Career library with search
- SQLite storage, previous records with search and delete
- Downloadable report (.txt and .html)

## Technology stack
Python 3.9+, Streamlit, SQLite (`sqlite3`), HTML/CSS

## Scoring rules (out of 100)
Skills 45 + interests 25 + favorite subject 12 + strongest subject 13 + working style 5.

## Install and run (Windows + VS Code)
1. Right-click the ZIP > **Extract All**.
2. VS Code: **File > Open Folder** and pick `Career_Recommendation_System`.
3. Open the terminal: **Terminal > New Terminal**.
4. Install: `py -m pip install -r requirements.txt`
5. Run: `py -m streamlit run main.py` (browser opens at http://localhost:8501)

## Troubleshooting
- `'py' is not recognized`: reinstall Python from python.org and tick "Add to PATH".
- `No module named streamlit`: rerun step 4.
- Port busy: `py -m streamlit run main.py --server.port 8502`
- Database problems: close the app and delete `career_records.db`; it is recreated on start.

## Structure
`main.py` (UI), `recommendation.py` (engine), `career_data.py` (careers), `database.py` (SQLite),
`report.py` (reports), `assets/style.css` (design), `career_records.db` (created on first run).
