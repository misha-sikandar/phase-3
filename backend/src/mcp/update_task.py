"""
MCP tool: Update Task

Updates task title or description by ID or title match.
"""

from typing import Optional
from ..core.database import db_pool
from datetime import datetime
from uuid import UUID


async def update_task(
    user_id: UUID,
    task_identifier: str,
    title: Optional[str] = None,
    description: Optional[str] = None
) -> dict:
    """
    Update a task's title or description.
    
    Args:
        user_id: User who owns the task
        task_identifier: Task UUID or title match
        title: New title (optional)
        description: New description (optional)
        
    Returns:
        Updated task as dict or error dict
    """
    try:
        # Validate title length if provided
        if title and len(title) > 500:
            return {
                "success": False,
                "error": "Title exceeds maximum length of 500 characters"
            }
        
        # Nothing to update
        if not title and not description:
            return {
                "success": False,
                "error": "No updates provided"
            }
        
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
            
            # Build update query
            updates = []
            params = []
            param_count = 3
            
            if title:
                updates.append(f"title = ${param_count}")
                params.append(title)
                param_count += 1
            
            if description:
                updates.append(f"description = ${param_count}")
                params.append(description)
                param_count += 1
            
            # Add updated_at and id/user_id
            updates.append(f"updated_at = ${param_count}")
            params.append(datetime.utcnow())
            param_count += 1
            
            params.append(row["id"])
            params.append(user_id)
            
            query = f"""
            UPDATE tasks
            SET {', '.join(updates)}
            WHERE id = ${param_count - 1} AND user_id = ${param_count}
            RETURNING id, user_id, title, description, completed
            """
            
            updated_row = await conn.fetchrow(query, *params)
        
        print(f"Task updated: {updated_row['title']} for user {user_id}")
        
        return {
            "success": True,
            "task": {
                "id": str(updated_row["id"]),
                "title": updated_row["title"],
                "description": updated_row["description"],
                "completed": updated_row["completed"]
            }
        }
        
    except Exception as e:
        print(f"Error updating task: {e}")
        return {
            "success": False,
            "error": f"Failed to update task: {str(e)}"
        }
