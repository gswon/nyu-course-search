from typing import List
from models import Course
from services.data_service import get_mock_courses
from services.embedding_service import EmbeddingService
from sentence_transformers import util
import torch

from services.albert_service import AlbertService

class SearchService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.albert_service = AlbertService()
        self.courses = get_mock_courses()
        self.course_descriptions = [course.description for course in self.courses]
        print("Precomputing course embeddings...")
        self.course_embeddings = self.embedding_service.get_embeddings(self.course_descriptions)
        print("Course embeddings computed.")

    def search(self, query: str, limit: int = 5, term: str = "1254") -> List[Course]:
        query_embedding = self.embedding_service.get_embedding(query)
        
        # Compute cosine similarity
        hits = util.semantic_search(query_embedding, self.course_embeddings, top_k=limit)
        top_hits = hits[0]
        
        results = []
        for hit in top_hits:
            course = self.courses[hit['corpus_id']]
            
            # Enrich with real Albert Data
            print(f"Enriching {course.id} for term {term}...")
            real_data = self.albert_service.fetch_schedule(course.id, term)
            if real_data:
                course.schedule = real_data['schedule']
                course.professor = real_data['instructor']
                # Map sections to Pydantic models
                # Need to import Section from models inside method or top
                # Assuming simple dict to dict mapping for now, but Course expects Section objects
                # We need to construct Section objects
                from models import Section
                course.sections = [Section(**s) for s in real_data.get('sections', [])]
            else:
                course.schedule = "Not offered this term / TBA"
                course.professor = "Staff"
                course.sections = []

            results.append(course)
            
        return results

    def get_course_by_id(self, course_id: str) -> Course:
        for course in self.courses:
            if course.id == course_id:
                return course
        return None
