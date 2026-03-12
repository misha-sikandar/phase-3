"""
MCP tool: List Tasks

Retrieves all tasks for a user, optionally filtered by completion status.
"""

from typing import Optional
from ..core.database import db_pool
from uuid import UUID


async def list_tasks(
    user_id: UUID,
    completed: Optional[bool] = None
) -> dict:
    """
    List tasks for a user.
    
    Args:
        user_id: User who owns the tasks
        completed: Optional filter by completion status (None = all tasks)
        
    Returns:
        List of tasks or error dict
    """
    try:
        # Build query
        query = """
        SELECT id, user_id, title, description, completed, created_at, updated_at
        FROM tasks
        WHERE user_id = $1
        """
        
        params = [user_id]
        
        if completed is not None:
            query += " AND completed = $2"
            params.append(completed)
        
        query += " ORDER BY created_at DESC"
        
        # Execute query
        async with db_pool._pool.acquire() as conn:
            rows = await conn.fetch(query, *params)
        
        tasks = []
        for row in rows:
            tasks.append({
                "id": str(row["id"]),
                "title": row["title"],
                "description": row["description"],
                "completed": row["completed"],
                "created_at": row["created_at"].isoformat(),
                "updated_at": row["updated_at"].isoformat()
            })
        
        print(f"Listed {len(tasks)} tasks for user {user_id}")
        
        return {
            "success": True,
            "tasks": tasks,
            "count": len(tasks)
        }
        
    except Exception as e:
        print(f"Error listing tasks: {e}")
        return {
            "success": False,
            "error": f"Failed to list tasks: {str(e)}"
        }
