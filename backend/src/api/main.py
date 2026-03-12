"""
FastAPI application initialization.

Sets up CORS, middleware, and database connections.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from ..core.database import db_pool
from ..core.logging import setup_logging
from ..core.config import settings
from .health import router as health_router
from .chat import router as chat_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup/shutdown."""
    # Startup
    setup_logging(debug=settings.debug)
    await db_pool.connect()
    print(f"{settings.project_name} starting up...")
    
    yield
    
    # Shutdown
    await db_pool.disconnect()
    print(f"{settings.project_name} shutting down...")


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    
    app = FastAPI(
        title=settings.project_name,
        version="1.0.0",
        description="AI-powered todo management via natural language chat",
        lifespan=lifespan
    )
    
    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:8000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(health_router, prefix="/health", tags=["health"])
    app.include_router(chat_router, prefix="/api", tags=["chat"])
    
    @app.get("/")
    async def root():
        """Root endpoint with API information."""
        return {
            "name": settings.project_name,
            "version": "1.0.0",
            "docs": "/docs"
        }
    
    return app


# Create app instance
app = create_app()
