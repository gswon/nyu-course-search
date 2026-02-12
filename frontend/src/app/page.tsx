"use client";

import React from 'react';
import { useRouter } from 'next/navigation';
import { SearchBar } from '@/components/SearchBar';
import { GraduationCap, BookOpen, Search } from 'lucide-react';

export default function Home() {
  const router = useRouter();

  const handleSearch = (query: string) => {
    if (query.trim()) {
      router.push(`/results?q=${encodeURIComponent(query)}`);
    }
  };

  return (
    <main className="min-h-screen bg-gradient-to-b from-gray-50 to-white flex flex-col items-center justify-center p-4">
      <div className="text-center mb-12 max-w-3xl">
        <div className="flex justify-center mb-6">
          <div className="p-4 bg-blue-600 rounded-2xl shadow-lg">
            <GraduationCap className="w-12 h-12 text-white" />
          </div>
        </div>
        <h1 className="text-5xl font-bold text-gray-900 mb-6 tracking-tight">
          NYU Course Search
        </h1>
        <p className="text-xl text-gray-600 mb-8 leading-relaxed">
          Find the perfect course using AI-powered semantic search.
          Discover professors, compare ratings, and build your ideal schedule.
        </p>
      </div>

      <div className="w-full max-w-2xl">
        <SearchBar onSearch={handleSearch} placeholder="Try 'intro to machine learning' or 'creative writing'..." />
      </div>

      <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8 text-center max-w-4xl w-full px-4">
        <div className="p-6 rounded-xl bg-white border border-gray-100 shadow-sm hover:shadow-md transition-shadow">
          <div className="mx-auto w-12 h-12 bg-blue-50 rounded-full flex items-center justify-center mb-4">
            <Search className="w-6 h-6 text-blue-600" />
          </div>
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Smart Search</h3>
          <p className="text-gray-500">Search by meaning, not just keywords. Find courses that match your interests.</p>
        </div>
        <div className="p-6 rounded-xl bg-white border border-gray-100 shadow-sm hover:shadow-md transition-shadow">
          <div className="mx-auto w-12 h-12 bg-purple-50 rounded-full flex items-center justify-center mb-4">
            <BookOpen className="w-6 h-6 text-purple-600" />
          </div>
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Detailed Insights</h3>
          <p className="text-gray-500">Get comprehensive course details, professor ratings, and schedule information.</p>
        </div>
        <div className="p-6 rounded-xl bg-white border border-gray-100 shadow-sm hover:shadow-md transition-shadow">
          <div className="mx-auto w-12 h-12 bg-green-50 rounded-full flex items-center justify-center mb-4">
            <GraduationCap className="w-6 h-6 text-green-600" />
          </div>
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Schedule Planning</h3>
          <p className="text-gray-500">Organize your selected courses and visualize your semester schedule.</p>
        </div>
      </div>
    </main>
  );
}
