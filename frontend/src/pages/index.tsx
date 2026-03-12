'use client';

/**
 * Home page - Todo Evolution App
 */

import React from 'react';
import { useRouter } from 'next/router';

export default function HomePage() {
  const router = useRouter();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Navigation */}
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-3">
              <span className="text-2xl">✅</span>
              <h1 className="text-xl font-bold text-gray-900">Todo Evolution</h1>
            </div>
            
            <button
              onClick={() => router.push('/chat')}
              className="px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white text-sm font-medium rounded-lg transition-colors"
            >
              🤖 AI Chat
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="text-center mb-12">
          <h2 className="text-5xl font-bold text-gray-900 mb-4">
            Manage Your Tasks with AI
          </h2>
          <p className="text-xl text-gray-600 mb-8">
            The smart way to stay organized. Just tell us what you need to do!
          </p>
          
          <div className="flex justify-center space-x-4">
            <button
              onClick={() => router.push('/chat')}
              className="px-8 py-4 bg-blue-500 hover:bg-blue-600 text-white text-lg font-semibold rounded-xl shadow-lg transition-all transform hover:scale-105"
            >
              🚀 Try AI Chat
            </button>
            <a
              href="http://localhost:8000/docs"
              target="_blank"
              rel="noopener noreferrer"
              className="px-8 py-4 bg-white hover:bg-gray-50 text-gray-700 text-lg font-semibold rounded-xl shadow-lg border border-gray-200 transition-all"
            >
              📖 API Docs
            </a>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mt-16">
          <div className="bg-white rounded-xl shadow-md p-6 text-center">
            <div className="text-4xl mb-4">💬</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">Natural Language</h3>
            <p className="text-gray-600">
              Just type naturally like &quot;Add a task to call the dentist tomorrow&quot;
            </p>
          </div>
          
          <div className="bg-white rounded-xl shadow-md p-6 text-center">
            <div className="text-4xl mb-4">🤖</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">AI-Powered</h3>
            <p className="text-gray-600">
              Powered by Google Gemini AI to understand your intentions
            </p>
          </div>
          
          <div className="bg-white rounded-xl shadow-md p-6 text-center">
            <div className="text-4xl mb-4">☁️</div>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">Always Synced</h3>
            <p className="text-gray-600">
              Your tasks are stored securely in the cloud with conversation history
            </p>
          </div>
        </div>

        {/* How It Works */}
        <div className="mt-16 bg-white rounded-xl shadow-md p-8">
          <h3 className="text-2xl font-bold text-gray-900 mb-6 text-center">
            How It Works
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            <div className="text-center">
              <div className="w-12 h-12 bg-blue-500 text-white rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-3">
                1
              </div>
              <h4 className="font-semibold text-gray-900 mb-2">Type Naturally</h4>
              <p className="text-sm text-gray-600">
                Tell the AI what you want to do in your own words
              </p>
            </div>
            
            <div className="text-center">
              <div className="w-12 h-12 bg-blue-500 text-white rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-3">
                2
              </div>
              <h4 className="font-semibold text-gray-900 mb-2">AI Understands</h4>
              <p className="text-sm text-gray-600">
                Gemini AI interprets your intent and extracts task details
              </p>
            </div>
            
            <div className="text-center">
              <div className="w-12 h-12 bg-blue-500 text-white rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-3">
                3
              </div>
              <h4 className="font-semibold text-gray-900 mb-2">Takes Action</h4>
              <p className="text-sm text-gray-600">
                Automatically adds, updates, or completes your tasks
              </p>
            </div>
            
            <div className="text-center">
              <div className="w-12 h-12 bg-blue-500 text-white rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-3">
                4
              </div>
              <h4 className="font-semibold text-gray-900 mb-2">Confirms</h4>
              <p className="text-sm text-gray-600">
                Get instant confirmation and see your updated task list
              </p>
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="mt-16 text-center text-sm text-gray-500">
          <p className="mb-2">
            Built with Next.js • FastAPI • Google Gemini • Neon PostgreSQL
          </p>
          <p>
            Phase 3 - AI Todo Chatbot • Hackathon 2026
          </p>
        </div>
      </main>
    </div>
  );
}
