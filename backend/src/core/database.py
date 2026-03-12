"""
Database connection management with asyncpg connection pool.

Provides async database connection for FastAPI application.
"""

import asyncpg
from typing import Optional
from .config import settings


class DatabasePool:
    """Manages asyncpg connection pool for Neon PostgreSQL."""
    
    def __init__(self):
        self._pool: Optional[asyncpg.Pool] = None
    
    async def connect(self) -> None:
        """Initialize database connection pool."""
        self._pool = await asyncpg.create_pool(
            dsn=settings.database_url,
            min_size=settings.db_pool_size,
            max_size=settings.db_pool_size + settings.db_max_overflow,
            command_timeout=60,
            ssl=True  # Neon requires SSL
        )
        print(f"Database connected with pool size: {settings.db_pool_size}")
    
    async def disconnect(self) -> None:
        """Close database connection pool."""
        if self._pool:
            await self._pool.close()
            print("Database disconnected")
    
    async def fetch(self, query: str, *args):
        """Execute SELECT query and return results."""
        async with self._pool.acquire() as conn:
            return await conn.fetch(query, *args)
    
    async def fetchrow(self, query: str, *args):
        """Execute SELECT query and return single row."""
        async with self._pool.acquire() as conn:
            return await conn.fetchrow(query, *args)
    
    async def execute(self, query: str, *args) -> str:
        """Execute command and return status."""
        async with self._pool.acquire() as conn:
            return await conn.execute(query, *args)
    
    async def fetchval(self, query: str, *args):
        """Execute query and return single value."""
        async with self._pool.acquire() as conn:
            return await conn.fetchval(query, *args)


# Global database pool instance
db_pool = DatabasePool()
