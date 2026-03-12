<!--
SYNC IMPACT REPORT
==================
Version change: N/A (new plan file)
Generated: 2026-03-08
Feature: 2-ai-todo-chatbot
-->

# Implementation Plan: AI Todo Chatbot

**Branch**: `2-ai-todo-chatbot` | **Date**: 2026-03-08 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification for AI-powered natural language todo management

## Summary

Build an AI-powered chatbot that allows users to manage todo tasks through natural language conversations. The system uses Google Gemini API for intent recognition, FastAPI backend with MCP tools for task operations, Next.js frontend with chat UI, and Neon PostgreSQL for persistent storage of tasks, conversations, and messages.

## Technical Context

**Language/Version**: Python 3.11+ (backend), TypeScript 5+ (frontend), Node.js 18+
**Primary Dependencies**: FastAPI, SQLModel, Google Gemini API, MCP SDK, Next.js 14+, Tailwind CSS, React Chat UI Kit, Better Auth (Phase II)
**Storage**: Neon PostgreSQL (connection URL from .env)
**Testing**: pytest (backend), Jest + React Testing Library (frontend)
**Target Platform**: Web application (responsive desktop/mobile)
**Performance Goals**: <2s response time for 95% of requests, support 100+ concurrent users
**Constraints**: Stateless server architecture, all state persisted in database
**Scale/Scope**: Single user per request, conversation history retained per user

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Justification |
|-----------|--------|---------------|
| I. API-First Design | ✅ PASS | Chat endpoint POST /api/{user_id}/chat with clear request/response contracts |
| II. Type Safety | ✅ PASS | TypeScript strict mode frontend, Pydantic models backend |
| III. Test-Driven Development | ✅ PASS | Plan includes unit/integration tests for all MCP tools and chat endpoint |
| IV. Security First | ✅ PASS | Better Auth integration, SQLModel ORM prevents injection, input validation |
| V. Responsive & Accessible UI | ✅ PASS | React Chat UI Kit with Tailwind, mobile-responsive design |
| VI. Incremental Delivery | ✅ PASS | 5-phase delivery with independent testable increments |
| VII. Natural Language First | ✅ PASS | Core feature - Gemini agent maps natural language to MCP tool calls |
| VIII. Graceful Error Handling | ✅ PASS | User-friendly error messages, internal technical logging |
| IX. Stateless Architecture | ✅ PASS | All conversation state in database, no in-memory sessions |

**GATE RESULT**: ✅ PASS - All constitution principles satisfied

## Project Structure

### Documentation (this feature)

```text
specs/2-ai-todo-chatbot/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   ├── chat-api.yaml    # OpenAPI spec for chat endpoint
│   └── mcp-tools.yaml   # MCP tool definitions
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/          # SQLModel definitions (Task, Conversation, Message)
│   ├── agents/          # Gemini agent logic
│   ├── mcp/             # MCP tool implementations
│   │   ├── add_task.py
│   │   ├── list_tasks.py
│   │   ├── complete_task.py
│   │   ├── delete_task.py
│   │   └── update_task.py
│   ├── api/             # FastAPI routes
│   │   └── chat.py      # POST /api/{user_id}/chat
│   └── core/            # Config, auth, database
└── tests/
    ├── unit/            # MCP tool unit tests
    ├── integration/     # API endpoint tests
    └── contract/        # API contract tests

frontend/
├── src/
│   ├── components/      # Chat UI components
│   ├── pages/           # Chat page
│   ├── services/        # API client
│   └── hooks/           # Chat state management
└── tests/
    ├── unit/            # Component tests
    └── integration/     # Chat flow tests
```

**Structure Decision**: Web application structure (Option 2) - separate frontend and backend directories with clear separation of concerns

## Complexity Tracking

No constitution violations requiring justification. All complexity is inherent to feature requirements.

## Implementation Phases

### Phase 0: Research & Setup
- Research Gemini API tool-calling patterns
- Research MCP SDK integration with FastAPI
- Document database connection pooling for Neon PostgreSQL
- Setup Better Auth integration for Phase II compatibility

### Phase 1: Core Infrastructure
- Database models (Task, Conversation, Message)
- MCP tool implementations (add, list, complete, delete, update)
- Chat endpoint with Gemini agent integration
- API contracts and OpenAPI documentation

### Phase 2: Frontend Chat Interface
- Next.js chat page with React Chat UI Kit
- Tailwind CSS styling responsive design
- API client service for chat endpoint
- Conversation state management

### Phase 3: Integration & Testing
- End-to-end chat flow testing
- MCP tool integration tests
- Error handling and edge cases
- Performance optimization

### Phase 4: Deployment & Documentation
- Environment configuration
- Quickstart guide
- API documentation
- User onboarding examples
