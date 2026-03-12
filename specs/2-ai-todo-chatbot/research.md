# Research: AI Todo Chatbot

**Feature**: 2-ai-todo-chatbot | **Date**: 2026-03-08

## Technical Decisions

### Decision 1: Gemini API Tool-Calling Pattern

**What was chosen**: Function calling with explicit tool definitions for each MCP operation

**Why chosen**: 
- Gemini's function calling provides structured intent recognition
- Maps naturally to MCP tool operations (add_task, list_tasks, etc.)
- Returns structured JSON for reliable tool invocation
- Built-in support for multi-turn conversations with context

**Alternatives considered**:
- Prompt-based intent classification: Less reliable, requires post-processing
- Fine-tuned models: Higher cost, more complex deployment
- Rule-based NLP: Less flexible for natural language variations

---

### Decision 2: MCP SDK Integration Pattern

**What was chosen**: MCP tools as Python modules with FastAPI dependency injection

**Why chosen**:
- Official MCP SDK provides standard tool interface
- FastAPI dependency injection enables clean testing
- Each tool is independently testable
- Tools can be exposed via MCP server for future integrations

**Alternatives considered**:
- Direct function calls in agent: Tighter coupling, harder to test
- Service layer abstraction: Additional complexity without clear benefit

---

### Decision 3: Database Connection Pooling for Neon PostgreSQL

**What was chosen**: SQLModel with asyncpg connection pool, pool_size=10, max_overflow=20

**Why chosen**:
- Neon PostgreSQL is serverless, benefits from connection pooling
- asyncpg provides async support for FastAPI
- Pool size balances resource usage and concurrency needs
- SQLModel provides SQLAlchemy compatibility with Pydantic integration

**Alternatives considered**:
- Direct connections: Resource exhaustion under load
- PgBouncer: Additional infrastructure complexity
- HTTP-based ORM: Less mature ecosystem

---

### Decision 4: Better Auth Integration

**What was chosen**: Reuse Phase II Better Auth system with session token validation

**Why chosen**:
- Maintains consistency across phases
- Existing user database and authentication flows
- No additional auth infrastructure needed
- Token-based auth works with stateless architecture

**Alternatives considered**:
- New auth system: Duplication of effort, user migration needed
- OAuth2 only: Overkill for single-user todo app
- API keys: Less secure, no user context

---

### Decision 5: Conversation History Management

**What was chosen**: Store full conversation history with pagination for retrieval

**Why chosen**:
- Enables context-aware responses
- Users can reference previous messages
- Supports multiple concurrent conversations per user
- Simple query pattern for history retrieval

**Alternatives considered**:
- Summary-based context: Loss of detail, complex implementation
- Fixed window (last N messages): Loses important context
- Vector embeddings: Overkill for simple todo domain

---

### Decision 6: Error Handling Strategy

**What was chosen**: Two-layer error handling (user-friendly messages + technical logging)

**Why chosen**:
- Users see helpful guidance, not stack traces
- Technical details logged for debugging
- Maintains conversation flow on errors
- Supports retry suggestions

**Alternatives considered**:
- Raw error exposure: Poor UX, security risk
- Silent failures: User confusion, no debugging info
- Generic errors only: Less helpful for recovery

---

## Best Practices Documented

### Gemini API Usage
- Set temperature=0.7 for balanced creativity/reliability
- Include conversation history in context (last 10 messages)
- Validate tool calls before execution
- Handle rate limiting with exponential backoff

### MCP Tool Design
- Each tool is idempotent where possible
- Tools return structured results with success/failure status
- Tools include validation of input parameters
- Error messages are descriptive for debugging

### Database Design
- UUIDs for primary keys (security, distribution)
- Timestamps with timezone (UTC)
- Indexes on user_id for all queries
- Soft deletes not needed (todos are simple)

### API Design
- RESTful endpoint: POST /api/{user_id}/chat
- Request includes optional conversation_id
- Response includes conversation_id, response text, tool_calls
- Authentication via Better Auth session token

---

## Unresolved Questions

None - all NEEDS CLARIFICATION items from technical context resolved.
