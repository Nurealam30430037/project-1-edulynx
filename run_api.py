from fastapi import FastAPI
from matcher.matcher import match_student_to_programs
import json

app = FastAPI(title="Edulynx Matcher API - Sprint 1")

@app.post("/match/")
def match(student_profile: dict):
    """
    Endpoint to match a student profile with available programs.
    """
    results = match_student_to_programs(student_profile)
    return {"student": student_profile.get("name", "Unknown"), "matches": results}

@app.get("/")
def root():
    return {"message": "Welcome to Edulynx Matcher API. Use /match endpoint."}
