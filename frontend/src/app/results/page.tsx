"use client";

import React, { useEffect, useState, Suspense } from 'react';
import { useSearchParams, useRouter } from 'next/navigation';
import { Course } from '@/types';
import { searchCourses } from '@/lib/api';
import { CourseCard } from '@/components/CourseCard';
import { SearchBar } from '@/components/SearchBar';
import { Loader2, ArrowLeft, Calendar } from 'lucide-react';

function ResultsContent() {
    const searchParams = useSearchParams();
    const router = useRouter();
    const query = searchParams.get('q');
    const [courses, setCourses] = useState<Course[]>([]);
    const [loading, setLoading] = useState(false);
    const [schedule, setSchedule] = useState<Course[]>([]);
    const [sortBy, setSortBy] = useState<'relevance' | 'title'>('relevance');
    const [term, setTerm] = useState('1264'); // Default Spring 2026

    const terms = [
        { text: "Summer 2026", value: "1266" },
        { text: "Spring 2026", value: "1264" },
        { text: "January 2026", value: "1262" },
        { text: "Fall 2025", value: "1258" },
        { text: "Summer 2025", value: "1256" },
        { text: "Spring 2025", value: "1254" },
        { text: "Fall 2024", value: "1248" },
    ];

    useEffect(() => {
        if (query) {
            setLoading(true);
            searchCourses(query, 5, term)
                .then(setCourses)
                .catch(console.error)
                .finally(() => setLoading(false));
        }
    }, [query, term]);

    const handleSearch = (newQuery: string) => {
        if (newQuery.trim()) {
            router.push(`/results?q=${encodeURIComponent(newQuery)}`);
        }
    };

    const addToSchedule = (course: Course) => {
        if (!schedule.find(c => c.id === course.id)) {
            setSchedule([...schedule, course]);
        }
    };

    const removeFromSchedule = (courseId: string) => {
        setSchedule(schedule.filter(c => c.id !== courseId));
    };

    const sortedCourses = [...courses].sort((a, b) => {
        if (sortBy === 'title') {
            return a.title.localeCompare(b.title);
        }
        return 0; // Default to relevance (original order)
    });

    return (
        <div className="min-h-screen bg-gray-50">
            <header className="bg-white shadow-sm sticky top-0 z-10">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
                    <div className="flex items-center justify-between">
                        <div className="flex items-center flex-1">
                            <button
                                onClick={() => router.push('/')}
                                className="mr-4 p-2 rounded-full hover:bg-gray-100 transition-colors"
                            >
                                <ArrowLeft className="w-5 h-5 text-gray-600" />
                            </button>
                            <div className="w-full max-w-xl">
                                <SearchBar key={query || "default"} onSearch={handleSearch} placeholder={query || "Search..."} />
                            </div>
                        </div>
                    </div>
                </div>
            </header>

            <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="flex flex-col lg:flex-row gap-8">
                    {/* Results Column */}
                    <div className="flex-1">
                        <div className="flex justify-between items-center mb-4">
                            <h2 className="text-xl font-semibold text-gray-900">
                                {loading ? 'Searching...' : `Results for "${query}"`}
                            </h2>
                            <div className="flex items-center space-x-2">
                                <label className="text-sm text-gray-600">Sort by:</label>
                                <select
                                    value={sortBy}
                                    onChange={(e) => setSortBy(e.target.value as any)}
                                    className="border border-gray-300 rounded-md text-sm p-1 ml-1"
                                >
                                    <option value="relevance">Relevance</option>
                                    <option value="title">Title</option>
                                </select>
                            </div>
                            <div className="flex items-center space-x-2 ml-4">
                                <label className="text-sm text-gray-600">Term:</label>
                                <select
                                    value={term}
                                    onChange={(e) => setTerm(e.target.value)}
                                    className="border border-gray-300 rounded-md text-sm p-1 ml-1"
                                >
                                    {terms.map(t => (
                                        <option key={t.value} value={t.value}>{t.text}</option>
                                    ))}
                                </select>
                            </div>
                        </div>


                        {loading ? (
                            <div className="flex justify-center py-12">
                                <Loader2 className="w-8 h-8 animate-spin text-blue-600" />
                            </div>
                        ) : (
                            <div className="grid grid-cols-1 gap-6">
                                {sortedCourses.map(course => (
                                    <CourseCard
                                        key={course.id}
                                        course={course}
                                        onAdd={() => addToSchedule(course)}
                                    />
                                ))}
                                {courses.length === 0 && !loading && (
                                    <div className="text-center py-12 text-gray-500">
                                        No courses found. Try a different query.
                                    </div>
                                )}
                            </div>
                        )}
                    </div>

                    {/* Schedule Sidebar */}
                    <div className="lg:w-80">
                        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 sticky top-24">
                            <div className="flex items-center mb-4">
                                <Calendar className="w-5 h-5 text-blue-600 mr-2" />
                                <h3 className="text-lg font-semibold text-gray-900">My Schedule</h3>
                            </div>

                            {schedule.length === 0 ? (
                                <p className="text-sm text-gray-500 text-center py-4">
                                    No courses added yet.
                                </p>
                            ) : (
                                <div className="space-y-3">
                                    {schedule.map(course => (
                                        <div key={course.id} className="bg-blue-50 rounded-lg p-3 text-sm relative group">
                                            <div className="font-medium text-blue-900">{course.id}</div>
                                            <div className="text-blue-700 truncate">{course.title}</div>
                                            <div className="text-blue-600 text-xs mt-1">{course.schedule}</div>
                                            <button
                                                onClick={() => removeFromSchedule(course.id)}
                                                className="absolute top-2 right-2 text-blue-400 hover:text-red-500 opacity-0 group-hover:opacity-100 transition-opacity"
                                            >
                                                x
                                            </button>
                                        </div>
                                    ))}
                                </div>
                            )}

                            {schedule.length > 0 && (
                                <button className="w-full mt-4 bg-gray-900 text-white py-2 rounded-lg text-sm font-medium hover:bg-gray-800 transition-colors">
                                    Export Schedule
                                </button>
                            )}
                        </div>
                    </div>
                </div>
            </main >
        </div >
    );
}

export default function Results() {
    return (
        <Suspense fallback={<div className="min-h-screen flex items-center justify-center"><Loader2 className="animate-spin" /></div>}>
            <ResultsContent />
        </Suspense>
    );
}
