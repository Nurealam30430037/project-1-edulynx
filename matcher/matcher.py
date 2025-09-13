import json
from pathlib import Path
from matcher.utils import validate_json, calculate_score

# Load config
CONFIG_PATH = Path(__file__).parent / "config.json"
with open(CONFIG_PATH) as f:
    CONFIG = json.load(f)

# Load sample programs
PROGRAMS_PATH = Path(__file__).parent / "fixtures" / "sample_programs.json"
with open(PROGRAMS_PATH) as f:
    PROGRAMS = json.load(f)

def match_student_to_programs(student_profile: dict):
    """Return ranked program matches for a given student profile."""
    # Validate input
    schema_path = Path(__file__).parent / "schemas" / "student_profile.schema.json"
    validate_json(student_profile, schema_path)

    results = []
    for program in PROGRAMS:
        score, category = calculate_score(student_profile, program, CONFIG)
        results.append({
            "program_id": program["program_id"],
            "title": program["title"],
            "institution": program.get("institution", ""),
            "country": program["country"],
            "score": score,
            "category": category
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results
