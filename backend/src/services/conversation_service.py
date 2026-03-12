"""
Conversation service for managing chat conversations and messages.

Handles conversation history retrieval and message persistence.
"""

from typing import List, Dict, Optional, Any
from ..core.database import db_pool
from uuid import UUID
from datetime import datetime


async def get_or_create_conversation(
    user_id: UUID,
    conversation_id: Optional[UUID] = None
) -> UUID:
    """
    Get existing conversation or create new one.
    
    Args:
        user_id: User identifier
        conversation_id: Optional conversation ID (creates new if not provided)
        
    Returns:
        Conversation UUID
    """
    async with db_pool._pool.acquire() as conn:
        if conversation_id:
            # Check if conversation exists
            row = await conn.fetchrow(
                """
                SELECT id FROM conversations
                WHERE id = $1 AND user_id = $2
                """,
                conversation_id,
                user_id
            )
            
            if row:
                return conversation_id
        
        # Create new conversation
        new_id = UUID(int=conn._protocol._connection._get_unique_id()) if hasattr(conn._protocol, '_connection') else UUID(bytes=b'\x00' * 16)
        import uuid
        new_id = uuid.uuid4()
        
        await conn.execute(
            """
            INSERT INTO conversations (id, user_id, created_at, updated_at)
            VALUES ($1, $2, $3, $4)
            """,
            new_id,
            user_id,
            datetime.utcnow(),
            datetime.utcnow()
        )
        
        return new_id


async def get_conversation_history(
    user_id: UUID,
    conversation_id: UUID,
    limit: int = 10
) -> List[Dict[str, str]]:
    """
    Get recent conversation history.
    
    Args:
        user_id: User identifier
        conversation_id: Conversation to retrieve
        limit: Number of messages to retrieve (default 10)
        
    Returns:
        List of messages with role and content
    """
    async with db_pool._pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT role, content
            FROM messages
            WHERE conversation_id = $1 AND user_id = $2
            ORDER BY created_at DESC
            LIMIT $3
            """,
            conversation_id,
            user_id,
            limit
        )
        
        # Reverse to get chronological order
        messages = [
            {"role": row["role"], "content": row["content"]}
            for row in reversed(rows)
        ]
        
        return messages


async def save_message(
    user_id: UUID,
    conversation_id: UUID,
    role: str,
    content: str
) -> None:
    """
    Save a message to the conversation.
    
    Args:
        user_id: User identifier
        conversation_id: Conversation to save to
        role: Message role ('user' or 'assistant')
        content: Message content
    """
    async with db_pool._pool.acquire() as conn:
        import uuid
        message_id = uuid.uuid4()
        
        # Insert message
        await conn.execute(
            """
            INSERT INTO messages (id, user_id, conversation_id, role, content, created_at)
            VALUES ($1, $2, $3, $4, $5, $6)
            """,
            message_id,
            user_id,
            conversation_id,
            role,
            content,
            datetime.utcnow()
        )
        
        # Update conversation timestamp
        await conn.execute(
            """
            UPDATE conversations
            SET updated_at = $3
            WHERE id = $1 AND user_id = $2
            """,
            conversation_id,
            user_id,
            datetime.utcnow()
        )


async def get_user_conversations(
    user_id: UUID,
    limit: int = 20
) -> List[Dict[str, Any]]:
    """
    Get user's conversations ordered by recency.
    
    Args:
        user_id: User identifier
        limit: Maximum conversations to return
        
    Returns:
        List of conversations with metadata
    """
    async with db_pool._pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT id, user_id, created_at, updated_at
            FROM conversations
            WHERE user_id = $1
            ORDER BY updated_at DESC
            LIMIT $2
            """,
            user_id,
            limit
        )
        
        conversations = [
            {
                "id": str(row["id"]),
                "created_at": row["created_at"].isoformat(),
                "updated_at": row["updated_at"].isoformat()
            }
            for row in rows
        ]
        
        return conversations
