"""
MCP tool: Complete Task

Marks a task as completed by its ID or title match.
"""

from typing import Optional
from ..core.database import db_pool
from datetime import datetime
from uuid import UUID


async def complete_task(
    user_id: UUID,
    task_identifier: str
) -> dict:
    """
    Mark a task as complete.
    
    Args:
        user_id: User who owns the task
        task_identifier: Task UUID or title match
        
    Returns:
        Updated task as dict or error dict
    """
    try:
        # Try to find task by UUID first
        task_id = None
        try:
            task_id = UUID(task_identifier)
        except ValueError:
            # Not a UUID, will search by title
            pass
        
        async with db_pool._pool.acquire() as conn:
            if task_id:
                # Find by UUID
                row = await conn.fetchrow(
                    """
                    SELECT id, user_id, title, description, completed
                    FROM tasks
                    WHERE id = $1 AND user_id = $2
                    """,
                    task_id,
                    user_id
                )
            else:
                # Find by title match (case-insensitive, partial match)
                row = await conn.fetchrow(
                    """
                    SELECT id, user_id, title, description, completed
                    FROM tasks
                    WHERE user_id = $1 
                    AND LOWER(title) LIKE LOWER($2)
                    AND completed = false
                    ORDER BY created_at DESC
                    LIMIT 1
                    """,
                    user_id,
                    f"%{task_identifier}%"
                )
            
            if not row:
                return {
                    "success": False,
                    "error": f"Task not found: {task_identifier}"
                }
            
            # Update task
            updated_at = datetime.utcnow()
            await conn.execute(
                """
                UPDATE tasks
                SET completed = true, updated_at = $3
                WHERE id = $1 AND user_id = $2
                """,
                row["id"],
                user_id,
                updated_at
            )
        
        print(f"Task completed: {row['title']} for user {user_id}")
        
        return {
            "success": True,
            "task": {
                "id": str(row["id"]),
                "title": row["title"],
                "description": row["description"],
                "completed": True
            }
        }
        
    except Exception as e:
        print(f"Error completing task: {e}")
        return {
            "success": False,
            "error": f"Failed to complete task: {str(e)}"
        }
