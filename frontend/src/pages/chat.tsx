'use client';

/**
 * Chat page - AI Todo Chatbot integration with Todo Evolution App
 */

import React, { useState, useEffect } from 'react';
import ChatWindow from '../components/ChatWindow';
import { healthCheck } from '../services/chatService';

export default function ChatPage() {
  // Mock user ID - in production, this comes from authentication
  const [userId] = useState('00000000-0000-0000-0000-000000000001');
  const [conversationId, setConversationId] = useState<string | undefined>();
  const [backendStatus, setBackendStatus] = useState<'online' | 'offline'>('offline');

  // Check backend health on mount
  useEffect(() => {
    const checkHealth = async () => {
      const health = await healthCheck();
      setBackendStatus(health ? 'online' : 'offline');
    };
    
    checkHealth();
    
    // Check every 30 seconds
    const interval = setInterval(checkHealth, 30000);
    return () => clearInterval(interval);
  }, []);

  const handleConversationChange = (id: string) => {
    setConversationId(id);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Navigation Bar */}
      <nav className="bg-white shadow-md border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-3">
              <span className="text-2xl">✅</span>
              <div>
                <h1 className="text-xl font-bold text-gray-900">Todo Evolution</h1>
                <p className="text-xs text-gray-500">AI-Powered Task Management</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-4">
              {/* Backend Status Indicator */}
              <div className="flex items-center space-x-2 px-3 py-1.5 rounded-full bg-gray-100">
                <div className={`w-2 h-2 rounded-full ${backendStatus === 'online' ? 'bg-green-500 animate-pulse' : 'bg-red-500'}`} />
                <span className={`text-xs font-medium ${backendStatus === 'online' ? 'text-green-700' : 'text-red-700'}`}>
                  {backendStatus === 'online' ? 'Backend Online' : 'Backend Offline'}
                </span>
              </div>
              
              {/* Navigation Links */}
              <a href="/" className="text-sm text-gray-600 hover:text-blue-600 transition-colors">
                Tasks
              </a>
              <a href="/chat" className="text-sm text-blue-600 font-medium">
                Chat
              </a>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto p-6">
        {/* Welcome Banner */}
        <div className="mb-6 bg-gradient-to-r from-blue-500 to-blue-600 rounded-xl p-6 shadow-lg text-white">
          <h2 className="text-2xl font-bold mb-2">🤖 AI Todo Chatbot</h2>
          <p className="text-blue-100">
            Manage your tasks naturally! Just tell me what you need to do, and I&apos;ll help you stay organized.
          </p>
        </div>

        {/* Chat Window */}
        <div className="mb-6">
          <ChatWindow
            userId={userId}
            conversationId={conversationId}
            onConversationChange={handleConversationChange}
          />
        </div>

        {/* Help Section */}
        <div className="bg-white rounded-xl shadow-md border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">
            💡 Try These Commands
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div className="flex items-start space-x-3 p-3 bg-blue-50 rounded-lg">
              <span className="text-blue-500 text-lg">📝</span>
              <div>
                <p className="font-medium text-gray-900 text-sm">Add a task</p>
                <p className="text-xs text-gray-600">&quot;Add a task to call the dentist tomorrow&quot;</p>
              </div>
            </div>
            <div className="flex items-start space-x-3 p-3 bg-green-50 rounded-lg">
              <span className="text-green-500 text-lg">📋</span>
              <div>
                <p className="font-medium text-gray-900 text-sm">List tasks</p>
                <p className="text-xs text-gray-600">&quot;Show me my tasks&quot;</p>
              </div>
            </div>
            <div className="flex items-start space-x-3 p-3 bg-purple-50 rounded-lg">
              <span className="text-purple-500 text-lg">✅</span>
              <div>
                <p className="font-medium text-gray-900 text-sm">Complete task</p>
                <p className="text-xs text-gray-600">&quot;Mark call dentist as complete&quot;</p>
              </div>
            </div>
            <div className="flex items-start space-x-3 p-3 bg-orange-50 rounded-lg">
              <span className="text-orange-500 text-lg">✏️</span>
              <div>
                <p className="font-medium text-gray-900 text-sm">Update task</p>
                <p className="text-xs text-gray-600">&quot;Change buy groceries to buy organic groceries&quot;</p>
              </div>
            </div>
            <div className="flex items-start space-x-3 p-3 bg-red-50 rounded-lg">
              <span className="text-red-500 text-lg">🗑️</span>
              <div>
                <p className="font-medium text-gray-900 text-sm">Delete task</p>
                <p className="text-xs text-gray-600">&quot;Delete the task about dentist appointment&quot;</p>
              </div>
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="mt-6 text-center text-xs text-gray-500">
          <p>Powered by Google Gemini AI • FastAPI • Neon PostgreSQL</p>
          <p className="mt-1">Phase 3 - AI Todo Chatbot</p>
        </div>
      </main>
    </div>
  );
}
