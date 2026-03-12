# Data Model: AI Todo Chatbot

**Feature**: 2-ai-todo-chatbot | **Date**: 2026-03-08

## Entities

### Task

Represents a todo item owned by a user.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL | Unique task identifier |
| user_id | UUID | FOREIGN KEY → User.id, NOT NULL, INDEX | Owner of the task |
| title | VARCHAR(500) | NOT NULL | Task title/description |
| description | TEXT | NULLABLE | Optional detailed description |
| completed | BOOLEAN | NOT NULL, DEFAULT FALSE | Completion status |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Last update timestamp |

**Indexes**: 
- `(user_id)` - Query tasks by user
- `(user_id, completed)` - Filter by completion status

**Validation Rules**:
- Title required, max 500 characters
- Description optional
- completed defaults to false
- updated_at auto-updates on modification

---

### Conversation

Represents a chat session owned by a user.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL | Unique conversation identifier |
| user_id | UUID | FOREIGN KEY → User.id, NOT NULL, INDEX | Owner of the conversation |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Creation timestamp |
| updated_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Last message timestamp |

**Indexes**: 
- `(user_id)` - Query conversations by user
- `(user_id, updated_at)` - Order conversations by recency

**Validation Rules**:
- user_id required
- updated_at auto-updates on new message

---

### Message

Represents a single message within a conversation.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | PRIMARY KEY, NOT NULL | Unique message identifier |
| user_id | UUID | FOREIGN KEY → User.id, NOT NULL, INDEX | Message owner |
| conversation_id | UUID | FOREIGN KEY → Conversation.id, NOT NULL, INDEX | Parent conversation |
| role | VARCHAR(20) | NOT NULL, CHECK IN ('user', 'assistant') | Message sender |
| content | TEXT | NOT NULL | Message content |
| created_at | TIMESTAMPTZ | NOT NULL, DEFAULT NOW() | Message timestamp |

**Indexes**: 
- `(conversation_id, created_at)` - Order messages in conversation
- `(user_id, created_at)` - Query messages by user chronologically

**Validation Rules**:
- role must be 'user' or 'assistant'
- content required
- conversation_id must exist

---

## Relationships

```
User (1) ──→ (M) Task
User (1) ──→ (M) Conversation
Conversation (1) ──→ (M) Message
User (1) ──→ (M) Message
```

**Cardinality Notes**:
- Each Task belongs to exactly one User
- Each Conversation belongs to exactly one User
- Each Message belongs to exactly one Conversation and one User
- Users can have unlimited Tasks, Conversations, and Messages

---

## State Transitions

### Task Lifecycle

```
[Created] ──→ [Updated] ──→ [Completed]
     │            │              │
     │            └──────────────┘ (can update after completion)
     └────────────────────────────→ [Deleted]
```

**Transitions**:
- Create: `created_at` set, `completed=false`
- Update: `updated_at` refreshed
- Complete: `completed=true`, `updated_at` refreshed
- Delete: Row removed (hard delete)

---

## SQLModel Definitions (Reference)

```python
# backend/src/models/task.py
class Task(SQLModel, table=True):
    __tablename__ = "tasks"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=500)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


# backend/src/models/conversation.py
class Conversation(SQLModel, table=True):
    __tablename__ = "conversations"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


# backend/src/models/message.py
class Message(SQLModel, table=True):
    __tablename__ = "messages"
    
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    conversation_id: UUID = Field(foreign_key="conversations.id", index=True)
    role: str = Field(sa_column=Column(String(20), CheckConstraint("role IN ('user', 'assistant')")))
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
```
