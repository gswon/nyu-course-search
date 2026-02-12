from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from typing import List

from models import Course, CourseSearchRequest, CourseResponse
from services.search_service import SearchService

# Global search_service variable
search_service = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global search_service
    # Initialize services on startup
    print("Initializing SearchService...")
    search_service = SearchService()
    yield
    # Clean up (if needed) on shutdown
    print("Shutting down...")

app = FastAPI(title="NYU Course Search API", lifespan=lifespan)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to NYU Course Search API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/search", response_model=CourseResponse)
def search_courses(request: CourseSearchRequest):
    if not search_service:
        return {"error": "Search service not initialized"}
    
    results = search_service.search(request.query, request.limit)
    return {"courses": results}

@app.get("/courses/{course_id}", response_model=Course)
def get_course(course_id: str):
    if not search_service:
        return {"error": "Search service not initialized"}
    
    course = search_service.get_course_by_id(course_id)
    if not course:
        return {"error": "Course not found"}
    return course
