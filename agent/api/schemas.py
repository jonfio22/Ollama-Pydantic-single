"""Request and response schemas for the API."""
from pydantic import BaseModel, Field
from typing import Optional


class ChatRequest(BaseModel):
    """Request body for chat endpoint."""

    prompt: str = Field(..., min_length=1, description="User message")
    conversation_id: Optional[str] = Field(
        None, description="Optional conversation ID for history tracking"
    )


class ChatResponse(BaseModel):
    """Response body for chat endpoint."""

    message: str = Field(..., description="Agent response")
    conversation_id: str = Field(..., description="Conversation identifier")


class HealthResponse(BaseModel):
    """Health check response."""

    status: str
    model: str
