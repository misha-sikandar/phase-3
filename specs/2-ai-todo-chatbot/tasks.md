# Tasks: AI Todo Chatbot

**Input**: Design documents from `/specs/2-ai-todo-chatbot/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below assume web application structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend project structure: backend/src/, backend/tests/
- [X] T002 Create frontend project structure: frontend/src/, frontend/tests/
- [X] T003 [P] Initialize backend with FastAPI, SQLModel, MCP SDK dependencies in backend/requirements.txt
- [X] T004 [P] Initialize frontend with Next.js 14+, Tailwind CSS, React Chat UI Kit in frontend/package.json
- [ ] T005 [P] Configure backend linting (ruff, black) in backend/pyproject.toml
- [ ] T006 [P] Configure frontend linting (ESLint, Prettier) in frontend/.eslintrc.json
- [X] T007 [P] Create .env.example with DATABASE_URL, GEMINI_API_KEY, BETTER_AUTH_SECRET, BETTER_AUTH_URL

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T008 Setup database connection with asyncpg pool in backend/src/core/database.py
- [ ] T009 [P] Create database migration script: backend/src/core/migrations/001_initial_schema.sql
- [ ] T010 [P] Implement Better Auth session validation middleware in backend/src/middleware/auth.py
- [ ] T011 [P] Setup FastAPI app with CORS middleware in backend/src/api/main.py
- [ ] T012 [P] Create base Pydantic schemas for request/response validation in backend/src/schemas/base.py
- [ ] T013 Configure structured logging (JSON format) in backend/src/core/logging.py
- [ ] T014 Setup environment configuration loader in backend/src/core/config.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Manage Todos via Natural Language Chat (Priority: P1) 🎯 MVP

**Goal**: Users can send natural language messages to add, list, and complete tasks via chat

**Independent Test**: Send messages like "Add a task to call the dentist", "Show me my tasks", "Mark call dentist as complete" and verify chatbot responds with correct task operations executed

### Implementation for User Story 1

- [ ] T015 [P] [US1] Create Task SQLModel in backend/src/models/task.py
- [ ] T016 [P] [US1] Create Conversation SQLModel in backend/src/models/conversation.py
- [ ] T017 [P] [US1] Create Message SQLModel in backend/src/models/message.py
- [ ] T018 [US1] Implement add_task MCP tool in backend/src/mcp/add_task.py
- [ ] T019 [US1] Implement list_tasks MCP tool in backend/src/mcp/list_tasks.py
- [ ] T020 [US1] Implement complete_task MCP tool in backend/src/mcp/complete_task.py
- [ ] T021 [US1] Create Gemini agent with tool-calling logic in backend/src/agents/gemini_agent.py
- [ ] T022 [US1] Implement POST /api/{user_id}/chat endpoint in backend/src/api/chat.py
- [ ] T023 [US1] Create conversation manager for history retrieval in backend/src/services/conversation_service.py
- [ ] T024 [US1] Add user-friendly response formatting in backend/src/services/response_formatter.py
- [ ] T025 [US1] Create ChatWindow component in frontend/src/components/ChatWindow.tsx
- [ ] T026 [US1] Create MessageBubble component in frontend/src/components/MessageBubble.tsx
- [ ] T027 [US1] Create InputBox component in frontend/src/components/InputBox.tsx
- [ ] T028 [US1] Create chat page in frontend/src/pages/chat.tsx
- [ ] T029 [US1] Implement API client service in frontend/src/services/chatService.ts
- [ ] T030 [US1] Add error handling for chat operations in backend/src/api/chat.py
- [ ] T031 [US1] Add logging for US1 operations (add, list, complete) in backend/src/mcp/*.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Persistent Conversation History (Priority: P2)

**Goal**: Users can maintain ongoing conversations across sessions with context awareness

**Independent Test**: Start a conversation, end session, return later, and verify chatbot has access to previous messages and can reference earlier tasks

### Implementation for User Story 2

- [ ] T032 [P] [US2] Add conversation history query methods in backend/src/services/conversation_service.py
- [ ] T033 [US2] Implement message persistence on each chat request in backend/src/api/chat.py
- [ ] T034 [US2] Add conversation context injection to Gemini agent in backend/src/agents/gemini_agent.py
- [ ] T035 [US2] Create conversation list UI in frontend/src/components/ConversationList.tsx
- [ ] T036 [US2] Implement conversation switching in frontend/src/hooks/useConversation.ts
- [ ] T037 [US2] Add conversation metadata (created_at, updated_at) to chat response in backend/src/api/chat.py
- [ ] T038 [US2] Implement conversation cleanup for empty messages in backend/src/services/message_service.py
- [ ] T039 [US2] Add logging for US2 operations (conversation persistence, context retrieval)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update and Delete Tasks via Chat (Priority: P3)

**Goal**: Users can modify or remove existing tasks through natural language commands

**Independent Test**: Create tasks, then send "Change buy groceries to buy organic groceries" and "Delete the task about dentist appointment" and verify correct tasks are updated or removed

### Implementation for User Story 3

- [ ] T040 [P] [US3] Implement update_task MCP tool in backend/src/mcp/update_task.py
- [ ] T041 [P] [US3] Implement delete_task MCP tool in backend/src/mcp/delete_task.py
- [ ] T042 [US3] Add update_task and delete_task to Gemini agent tool definitions in backend/src/agents/gemini_agent.py
- [ ] T043 [US3] Implement task disambiguation logic for ambiguous references in backend/src/mcp/update_task.py
- [ ] T044 [US3] Add "task not found" error handling in backend/src/mcp/update_task.py
- [ ] T045 [US3] Add "task not found" error handling in backend/src/mcp/delete_task.py
- [ ] T046 [US3] Update chat endpoint to support update/delete operations in backend/src/api/chat.py
- [ ] T047 [US3] Add confirmation messages for update/delete operations in backend/src/services/response_formatter.py
- [ ] T048 [US3] Add logging for US3 operations (update, delete) in backend/src/mcp/*.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T049 [P] Create quickstart.md with setup instructions in specs/2-ai-todo-chatbot/quickstart.md
- [ ] T050 [P] Update README.md with AI Todo Chatbot feature documentation
- [ ] T051 [P] Create API documentation in backend/docs/api.md
- [ ] T052 Code cleanup and refactoring across all MCP tools
- [ ] T053 Performance optimization for database queries (add indexes if needed)
- [ ] T054 Security hardening (input validation, SQL injection prevention review)
- [ ] T055 [P] Create user onboarding examples in frontend/src/docs/examples.md
- [ ] T056 [P] Validate quickstart.md by following setup steps end-to-end
- [ ] T057 Add rate limiting for chat endpoint in backend/src/middleware/rate_limit.py
- [ ] T058 Configure health check endpoint in backend/src/api/health.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds on US1 infrastructure but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Builds on US1 infrastructure but independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003-T007)
- All Foundational tasks marked [P] can run in parallel (T009-T012)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Create Task SQLModel in backend/src/models/task.py"
Task: "Create Conversation SQLModel in backend/src/models/conversation.py"
Task: "Create Message SQLModel in backend/src/models/message.py"

# Launch MCP tools in parallel after models complete:
Task: "Implement add_task MCP tool in backend/src/mcp/add_task.py"
Task: "Implement list_tasks MCP tool in backend/src/mcp/list_tasks.py"
Task: "Implement complete_task MCP tool in backend/src/mcp/complete_task.py"

# Launch frontend components in parallel:
Task: "Create ChatWindow component in frontend/src/components/ChatWindow.tsx"
Task: "Create MessageBubble component in frontend/src/components/MessageBubble.tsx"
Task: "Create InputBox component in frontend/src/components/InputBox.tsx"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Send "Add a task to test MVP" → Verify task created
   - Send "Show me my tasks" → Verify task listed
   - Send "Mark test task as complete" → Verify task completed
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (T015-T031)
   - Developer B: User Story 2 (T032-T039)
   - Developer C: User Story 3 (T040-T048)
3. Stories complete and integrate independently

---

## Task Summary

| Phase | Description | Task Count |
|-------|-------------|------------|
| Phase 1 | Setup | 7 tasks |
| Phase 2 | Foundational | 7 tasks |
| Phase 3 | User Story 1 (MVP) | 17 tasks |
| Phase 4 | User Story 2 | 8 tasks |
| Phase 5 | User Story 3 | 9 tasks |
| Phase 6 | Polish | 10 tasks |
| **Total** | **All phases** | **58 tasks** |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
