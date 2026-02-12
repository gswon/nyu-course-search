export interface Course {
    id: string;
    title: string;
    description: string;
    professor: string;
    schedule: string;
    location?: string;
    sections?: Section[];
}

export interface Section {
    number: string;
    type: string;
    status: string;
    meetings: string;
    instructor: string;
    crn: string;
}

export interface SearchResponse {
    courses: Course[];
}
