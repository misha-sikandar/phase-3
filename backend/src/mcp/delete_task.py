"""
MCP tool: Delete Task

Permanently deletes a task by ID or title match.
"""

from typing import Optional
from ..core.database import db_pool
from uuid import UUID


async def delete_task(
    user_id: UUID,
    task_identifier: str
) -> dict:
    """
    Delete a task permanently.
    
    Args:
        user_id: User who owns the task
        task_identifier: Task UUID or title match
        
    Returns:
        Success dict or error dict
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
                    SELECT id, title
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
                    SELECT id, title
                    FROM tasks
                    WHERE user_id = $1 
                    AND LOWER(title) LIKE LOWER($2)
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
            
            # Delete task
            await conn.execute(
                """
                DELETE FROM tasks
                WHERE id = $1 AND user_id = $2
                """,
                row["id"],
                user_id
            )
        
        print(f"Task deleted: {row['title']} for user {user_id}")
        
        return {
            "success": True,
            "deleted": {
                "id": str(row["id"]),
                "title": row["title"]
            }
        }
        
    except Exception as e:
        print(f"Error deleting task: {e}")
        return {
            "success": False,
            "error": f"Failed to delete task: {str(e)}"
        }
