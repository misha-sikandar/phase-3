"""
Health check endpoint.

Provides application health status for monitoring.
"""

from fastapi import APIRouter
from datetime import datetime
from ..schemas.base import HealthResponse

router = APIRouter()


@router.get("", response_model=HealthResponse)
async def health_check():
    """Check application health status."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0"
    }
