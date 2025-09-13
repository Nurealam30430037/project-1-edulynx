import json
from matcher.matcher import match_student_to_programs

def test_matcher():
    with open("matcher/fixtures/sample_students.json") as f:
        student = json.load(f)

    results = match_student_to_programs(student)
    assert isinstance(results, list)
    assert "program_id" in results[0]
    assert "score" in results[0]
