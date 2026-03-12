/**
 * Chat API service for communicating with the backend.
 * 
 * Handles all API calls to the AI Todo Chatbot backend.
 */

import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const API_V1_URL = `${API_URL}/v1`;

export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface ToolCall {
  tool: string;
  args: Record<string, any>;
  success: boolean;
  result?: any;
  error?: string;
}

export interface ChatResponse {
  conversation_id: string;
  response: string;
  tool_calls: ToolCall[];
}

export interface Conversation {
  id: string;
  created_at: string;
  updated_at: string;
}

/**
 * Send a message to the AI chatbot
 */
export async function sendMessage(
  userId: string,
  message: string,
  conversationId?: string,
  authToken?: string
): Promise<ChatResponse | null> {
  const url = `${API_V1_URL}/chat/chat`;

  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
  };

  if (authToken) {
    headers['Authorization'] = `Bearer ${authToken}`;
  }

  try {
    const response = await axios.post(
      url,
      { message, conversation_id: conversationId, user_id: userId },
      {
        headers,
        timeout: 30000 // 30 second timeout
      }
    );

    return response.data;
  } catch (error: any) {
    console.error('Chat API Error:', error);

    // Handle different error types
    if (error.code === 'ECONNREFUSED') {
      throw new Error('Cannot connect to server. Please ensure the backend is running.');
    } else if (error.code === 'ECONNABORTED') {
      throw new Error('Request timed out. Please try again.');
    } else if (error.response) {
      // Server responded with error
      throw new Error(error.response.data?.detail || 'Server error occurred');
    } else {
      throw new Error('Network error. Please check your connection.');
    }
  }
}

/**
 * List all conversations for a user
 */
export async function listConversations(
  userId: string,
  authToken?: string
): Promise<Conversation[]> {
  const url = `${API_URL}/api/${userId}/conversations`;
  
  const headers: Record<string, string> = {};
  
  if (authToken) {
    headers['Authorization'] = `Bearer ${authToken}`;
  }
  
  try {
    const response = await axios.get(url, { headers });
    return response.data;
  } catch (error) {
    console.error('Error listing conversations:', error);
    return [];
  }
}

/**
 * Health check endpoint
 */
export async function healthCheck(): Promise<{ status: string; timestamp: string; version: string } | null> {
  const url = `${API_URL}/health`;
  try {
    const response = await axios.get(url);
    return response.data;
  } catch (error) {
    console.error('Health check failed:', error);
    return null;
  }
}
