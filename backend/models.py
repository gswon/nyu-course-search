from pydantic import BaseModel
from typing import List, Optional

class Section(BaseModel):
    number: str       # e.g. "001"
    type: str         # e.g. "LEC", "REC"
    status: str       # e.g. "A" (Available), "C" (Closed)
    meetings: str     # e.g. "MW 9:30-10:45a"
    instructor: str   # e.g. "Staff"
    crn: str

class Course(BaseModel):
    id: str
    title: str
    description: str
    professor: str
    schedule: str
    location: Optional[str] = None
    sections: Optional[List[Section]] = []

class CourseSearchRequest(BaseModel):
    query: str
    limit: int = 5
    term: Optional[str] = "1254" # Default Spring 2025

class CourseResponse(BaseModel):
    courses: List[Course]
