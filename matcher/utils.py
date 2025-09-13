import json
from jsonschema import validate
from pathlib import Path

def validate_json(data: dict, schema_path: Path):
    """Validate input JSON against schema."""
    with open(schema_path) as f:
        schema = json.load(f)
    validate(instance=data, schema=schema)

def calculate_score(student: dict, program: dict, config: dict):
    """Calculate match score between student and program."""
    weights = config["weights"]
    thresholds = config["thresholds"]

    score = 0

    # GPA
    gpa_score = min(student["gpa"] / program["min_gpa"], 1.0) * 100 if program["min_gpa"] > 0 else 100
    score += gpa_score * weights["gpa"]

    # English
    eng_req = program["min_english"]
    eng_score = min(student["english"]["overall"] / eng_req, 1.0) * 100 if eng_req > 0 else 100
    score += eng_score * weights["english"]

    # Budget
    budget_score = 100 if student["budget_per_year"] >= program["tuition_per_year"] else (student["budget_per_year"] / program["tuition_per_year"]) * 100
    score += budget_score * weights["budget"]

    # Field Alignment
    overlap = len(set(student["background_keywords"]).intersection(set(program["field_keywords"])))
    field_score = (overlap / len(program["field_keywords"])) * 100 if program["field_keywords"] else 0
    score += field_score * weights["field_alignment"]

    # Final normalized score (0–100)
    final_score = round(score, 2)

    # Category
    if final_score >= thresholds["safe"]:
        category = "Safe"
    elif final_score >= thresholds["moderate"]:
        category = "Moderate"
    else:
        category = "Reach"

    return final_score, category
