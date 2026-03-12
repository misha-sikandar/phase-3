# Quickstart: AI Todo Chatbot

**Feature**: 2-ai-todo-chatbot | **Date**: 2026-03-08

## Overview

The AI Todo Chatbot allows users to manage tasks through natural language conversations. This guide covers setup, configuration, and basic usage.

---

## Prerequisites

- Python 3.11+
- Node.js 18+
- Neon PostgreSQL database URL
- Google Gemini API key
- Phase II Better Auth system running

---

## Backend Setup

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create `.env` file in backend directory:

```bash
# Database
DATABASE_URL=postgresql://user:password@host.neon.tech/dbname

# AI
GEMINI_API_KEY=your_gemini_api_key

# Authentication (from Phase II)
BETTER_AUTH_SECRET=your_auth_secret
BETTER_AUTH_URL=http://localhost:3000

# Server
HOST=0.0.0.0
PORT=8000
```

### 3. Run Database Migrations

```bash
python -m backend.src.core.db migrate
```

### 4. Start Backend Server

```bash
uvicorn backend.src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Server runs at: `http://localhost:8000`
API docs at: `http://localhost:8000/docs`

---

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Environment Variables

Create `.env.local` file in frontend directory:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3. Start Development Server

```bash
npm run dev
```

Frontend runs at: `http://localhost:3000`

---

## Usage Examples

### Starting a New Conversation

Navigate to the chat page and send your first message:

```
User: Add a task to call the dentist tomorrow
Assistant: I've added "Call the dentist tomorrow" to your todo list! Is there anything else you'd like me to help with?
```

### Listing Tasks

```
User: Show me my tasks
Assistant: You have 3 tasks:
1. Call the dentist tomorrow ⬜
2. Buy groceries ⬜
3. Finish project report ✅
```

### Completing a Task

```
User: Mark call dentist as complete
Assistant: Great job! I've marked "Call the dentist tomorrow" as complete. You have 2 tasks remaining.
```

### Updating a Task

```
User: Change buy groceries to buy organic groceries
Assistant: Done! I've updated your task to "Buy organic groceries".
```

### Deleting a Task

```
User: Delete the task about project report
Assistant: I've removed "Finish project report" from your todo list.
```

---

## API Testing

### Using curl

```bash
# Send a chat message
curl -X POST http://localhost:8000/api/{user_id}/chat \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {session_token}" \
  -d '{
    "message": "Add a task to test the API"
  }'
```

### Using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/api/{user_id}/chat",
    headers={"Authorization": "Bearer {session_token}"},
    json={"message": "Add a task to test the API"}
)

print(response.json())
```

---

## Troubleshooting

### Backend won't start

- Check DATABASE_URL is valid
- Verify GEMINI_API_KEY is set
- Ensure port 8000 is not in use

### Frontend won't start

- Check Node.js version (18+)
- Ensure `.env.local` exists
- Verify port 3000 is not in use

### Chat responses are slow

- Check Gemini API rate limits
- Verify database connection pool settings
- Review server logs for bottlenecks

### Authentication errors

- Confirm Better Auth is running
- Verify session token is valid
- Check BETTER_AUTH_URL configuration

---

## Next Steps

- Review API documentation at `/docs`
- Read MCP tools specification in `contracts/mcp-tools.yaml`
- Run test suite: `pytest` (backend), `npm test` (frontend)
- Deploy to production following deployment guide
