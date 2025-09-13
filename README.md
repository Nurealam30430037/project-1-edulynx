# Edulynx Matcher (Sprint 1)

This project implements a **rule-based AI matching engine** that recommends study-abroad programs to students, classifying them into **Safe / Moderate / Reach** categories.

## Features
- Student & Program JSON schema validation
- Rule-based scoring engine (GPA, English, Budget, Field Alignment)
- Safe/Moderate/Reach categories based on thresholds
- FastAPI lightweight API (`run_api.py`)
- CLI example runner (`examples/cli_run.py`)
- Synthetic student & program fixtures
- Logging for scoring results

## Installation & Usage
1. Clone or unzip this project.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Place your Excel dataset into `data/eligibility_scoring_dataset.xlsx`.
4. Run the API:
   ```bash
   python run_api.py
   ```
   Visit `http://127.0.0.1:8000/docs` for interactive API docs.
5. Or run via CLI:
   ```bash
   python examples/cli_run.py
   ```
