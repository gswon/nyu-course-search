import React from 'react';
import { Course } from '@/types';
import { MapPin, Clock, User } from 'lucide-react';
import { clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

interface CourseCardProps {
    course: Course;
    className?: string;
    onAdd?: (course: Course) => void;
}

export const CourseCard: React.FC<CourseCardProps> = ({ course, className, onAdd }) => {
    const [expanded, setExpanded] = React.useState(false);

    return (
        <div className={twMerge("bg-white shadow-md rounded-lg p-6 border border-gray-100 hover:shadow-lg transition-shadow", className)}>
            <div className="flex justify-between items-start mb-2">
                <div>
                    <h3 className="text-lg font-bold text-gray-900">{course.id}</h3>
                    <h2 className="text-xl font-semibold text-gray-800">{course.title}</h2>
                </div>
            </div>

            <p className="text-gray-600 mb-4 line-clamp-3">{course.description}</p>

            {/* Main Schedule Info (Summary) */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-sm text-gray-500 mb-4">
                <div className="flex items-center">
                    <User className="w-4 h-4 mr-2" />
                    {course.professor || "Staff"}
                </div>
                {!course.sections || course.sections.length === 0 ? (
                    <div className="flex items-center">
                        <Clock className="w-4 h-4 mr-2" />
                        {course.schedule}
                    </div>
                ) : (
                    <div className="flex items-center">
                        <Clock className="w-4 h-4 mr-2" />
                        {course.sections.length} Sections Available
                    </div>
                )}
            </div>

            {/* Section List Toggle */}
            {course.sections && course.sections.length > 0 && (
                <div className="mt-4 border-t pt-2">
                    <button
                        onClick={() => setExpanded(!expanded)}
                        className="text-blue-600 text-sm font-medium hover:underline flex items-center"
                    >
                        {expanded ? "Hide Sections" : "View Sections"}
                    </button>

                    {expanded && (
                        <div className="mt-2 space-y-2">
                            {course.sections.map((section) => (
                                <div key={section.number} className="flex justify-between items-center text-sm bg-gray-50 p-2 rounded">
                                    <div>
                                        <span className="font-semibold">{section.type} {section.number}</span>
                                        <div className="text-xs text-gray-600">{section.meetings}</div>
                                        {section.instructor !== "Staff" && (
                                            <div className="text-xs text-gray-500">{section.instructor}</div>
                                        )}
                                    </div>
                                    {onAdd && (
                                        <button
                                            onClick={() => onAdd({
                                                ...course,
                                                // Create a unique ID for the schedule based on section
                                                id: `${course.id}-${section.number}`,
                                                title: `${course.title} (${section.type} ${section.number})`,
                                                schedule: section.meetings,
                                                professor: section.instructor
                                            })}
                                            className="text-xs bg-blue-100 text-blue-700 px-2 py-1 rounded hover:bg-blue-200"
                                        >
                                            Add
                                        </button>
                                    )}
                                </div>
                            ))}
                        </div>
                    )}
                </div>
            )}


            {/* Fallback Add Button if no sections or collapsed (optional, but requested sections specific) */}
            {onAdd && (!course.sections || course.sections.length === 0) && (
                <button
                    onClick={() => onAdd(course)}
                    className="w-full mt-4 bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded transition-colors"
                >
                    Add to Schedule
                </button>
            )}
        </div>
    );
};
