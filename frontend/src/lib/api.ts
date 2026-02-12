import { Course, SearchResponse } from '../types';

const API_BASE_URL = 'http://localhost:8000';

export async function searchCourses(query: string, limit: number = 5, term: string = "1264"): Promise<Course[]> {
    const response = await fetch(`${API_BASE_URL}/search`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query, limit, term }),
    });

    if (!response.ok) {
        throw new Error('Failed to fetch courses');
    }

    const data: SearchResponse = await response.json();
    return data.courses;
}

export async function getCourse(id: string): Promise<Course> {
    const response = await fetch(`${API_BASE_URL}/courses/${id}`);

    if (!response.ok) {
        throw new Error('Failed to fetch course');
    }

    const data: Course = await response.json();
    return data;
}
