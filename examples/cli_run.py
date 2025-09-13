import json
from matcher.matcher import match_student_to_programs

if __name__ == "__main__":
    with open("matcher/fixtures/sample_students.json") as f:
        student = json.load(f)

    print("Student Profile:")
    print(json.dumps(student, indent=2))

    results = match_student_to_programs(student)

    print("\nRecommended Programs:")
    print(json.dumps(results, indent=2))
