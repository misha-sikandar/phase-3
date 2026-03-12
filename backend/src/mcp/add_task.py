"""
MCP tool: Add Task

Creates a new task for the user via natural language intent.
"""

from sqlmodel import Session, select
from typing import Optional
from ..models.task import Task
from ..core.database import db_pool
from datetime import datetime
from uuid import UUID


async def add_task(
    user_id: UUID,
    title: str,
    description: Optional[str] = None
) -> dict:
    """
    Add a new task for the user.
    
    Args:
        user_id: User who owns the task
        title: Task title (required, max 500 chars)
        description: Optional task description
        
    Returns:
        Created task as dict or error dict
    """
    try:
        # Validate title length
        if len(title) > 500:
            return {
                "success": False,
                "error": "Title exceeds maximum length of 500 characters"
            }
        
        # Create task
        new_task = Task(
            user_id=user_id,
            title=title,
            description=description,
            completed=False,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        # Save to database
        async with db_pool._pool.acquire() as conn:
            # Insert task
            await conn.execute(
                """
                INSERT INTO tasks (id, user_id, title, description, completed, created_at, updated_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7)
                """,
                new_task.id,
                new_task.user_id,
                new_task.title,
                new_task.description,
                new_task.completed,
                new_task.created_at,
                new_task.updated_at
            )
        
        print(f"Task added: {title} for user {user_id}")
        
        return {
            "success": True,
            "task": {
                "id": str(new_task.id),
                "title": new_task.title,
                "description": new_task.description,
                "completed": new_task.completed
            }
        }
        
    except Exception as e:
        print(f"Error adding task: {e}")
        return {
            "success": False,
            "error": f"Failed to add task: {str(e)}"
        }
