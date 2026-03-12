"""
Base Pydantic schemas for request/response validation.

Provides common schema patterns used across the API.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Any, Dict
from datetime import datetime
from uuid import UUID


class BaseSchema(BaseModel):
    """Base schema with common configuration."""
    
    class Config:
        from_attributes = True
        populate_by_name = True


# Chat API Schemas

class ChatRequest(BaseSchema):
    """Request schema for chat endpoint."""
    
    message: str = Field(..., min_length=1, max_length=2000)
    conversation_id: Optional[UUID] = None


class ToolCall(BaseSchema):
    """Schema for MCP tool call result."""
    
    tool: str
    args: Dict[str, Any]
    success: bool
    result: Optional[Any] = None
    error: Optional[str] = None


class ChatResponse(BaseSchema):
    """Response schema for chat endpoint."""
    
    conversation_id: UUID
    response: str
    tool_calls: List[ToolCall]


# Error Schema

class ErrorResponse(BaseSchema):
    """Schema for error responses."""
    
    error: str
    detail: str
    status_code: int = 500


# Health Check Schema

class HealthResponse(BaseSchema):
    """Schema for health check endpoint."""
    
    status: str
    timestamp: datetime
    version: str
