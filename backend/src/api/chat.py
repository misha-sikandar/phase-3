"""
Chat API endpoint for AI todo management.

POST /api/{user_id}/chat - Send message to AI chatbot
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any, Optional
from uuid import UUID
from ..schemas.base import ChatRequest, ChatResponse, ToolCall, ErrorResponse
from ..middleware.auth import get_current_user
from ..agents.gemini_agent import agent
from ..services.conversation_service import (
    get_or_create_conversation,
    get_conversation_history,
    save_message
)

router = APIRouter()


@router.post(
    "/{user_id}/chat",
    response_model=ChatResponse,
    responses={
        401: {"model": ErrorResponse},
        500: {"model": ErrorResponse}
    }
)
async def chat(
    request: ChatRequest,
    user_id: UUID,
    current_user: Optional[dict] = Depends(get_current_user)
) -> ChatResponse:
    """
    Send a message to the AI chatbot for todo management.
    
    The chatbot will:
    1. Interpret your natural language message
    2. Execute appropriate task operations (add, list, complete, delete, update)
    3. Return a friendly response with results
    
    Args:
        request: Chat request with message and optional conversation_id
        user_id: User identifier from path
        current_user: Authenticated user from session
        
    Returns:
        Chat response with conversation_id, response text, and tool calls
    """
    try:
        # Get or create conversation
        conversation_id = request.conversation_id or await get_or_create_conversation(user_id)
        
        # Save user message
        await save_message(
            user_id=user_id,
            conversation_id=conversation_id,
            role="user",
            content=request.message
        )
        
        # Get conversation history for context
        history = await get_conversation_history(
            user_id=user_id,
            conversation_id=conversation_id,
            limit=10
        )
        
        # Process message with Gemini agent
        result = await agent.process_message(
            user_id=user_id,
            message=request.message,
            conversation_history=history
        )
        
        if not result["success"]:
            raise HTTPException(
                status_code=500,
                detail=result.get("error", "Failed to process message")
            )
        
        # Save assistant response
        await save_message(
            user_id=user_id,
            conversation_id=conversation_id,
            role="assistant",
            content=result["response"]
        )
        
        # Build tool calls for response
        tool_calls = [
            ToolCall(
                tool=call["tool"],
                args=call["args"],
                success=call["success"],
                result=call.get("result"),
                error=call.get("error")
            )
            for call in result.get("tool_calls", [])
        ]
        
        return ChatResponse(
            conversation_id=conversation_id,
            response=result["response"],
            tool_calls=tool_calls
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Chat endpoint error: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process message: {str(e)}"
        )


@router.get(
    "/{user_id}/conversations",
    response_model=List[Dict[str, Any]],
    responses={401: {"model": ErrorResponse}}
)
async def list_conversations(
    user_id: UUID,
    current_user: dict = Depends(get_current_user)
) -> List[Dict[str, Any]]:
    """
    List all conversations for the user.
    
    Returns conversations ordered by last update time.
    """
    try:
        conversations = await get_user_conversations(user_id)
        return conversations
    except Exception as e:
        print(f"List conversations error: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to list conversations: {str(e)}"
        )
