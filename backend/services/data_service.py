from typing import List
import json
import os
from models import Course

def get_mock_courses() -> List[Course]:
    # Try to load from courses.json
    try:
        file_path = os.path.join(os.path.dirname(__file__), '..', 'courses.json')
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                courses_data = json.load(f)
                return [Course(**c) for c in courses_data]
    except Exception as e:
        print(f"Error loading courses.json: {e}")

    # Fallback to hardcoded mock data if file missing or error
    return [
       Course(
            id="CSCI-UA.0101",
            title="Introduction to Computer Science",
            description="Fallback data...",
            professor="Nathan Hull",
            schedule="Tue, Thu 2:00 PM"
       )
    ]
