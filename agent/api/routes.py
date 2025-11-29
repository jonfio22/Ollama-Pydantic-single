"""FastAPI routes for the agent API."""
import uuid
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from agent.core.dependencies import get_memory_service
from agent.services.memory_service import MemoryService
from agent.api.schemas import ChatRequest, ChatResponse
from agent.api.streaming import stream_agent_response

router = APIRouter(prefix="/api/v1", tags=["chat"])


def get_agent():
    """Lazy import agent to avoid circular imports."""
    from agent.core.agent import agent
    return agent


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(
    request: ChatRequest,
    memory_service: MemoryService = Depends(get_memory_service),
):
    """
    Non-streaming chat endpoint.

    Send a message and receive the complete response.
    """
    agent = get_agent()
    deps = {"memory_service": memory_service}

    result = await agent.run(request.prompt, deps=deps)

    conversation_id = request.conversation_id or str(uuid.uuid4())

    return ChatResponse(
        message=result.output,
        conversation_id=conversation_id,
    )


@router.post("/chat/stream")
async def chat_stream_endpoint(
    request: ChatRequest,
    memory_service: MemoryService = Depends(get_memory_service),
):
    """
    Streaming chat endpoint using Server-Sent Events (SSE).

    Send a message and receive the response as a stream of chunks.
    """
    agent = get_agent()

    async def generate():
        deps = {"memory_service": memory_service}
        async with agent.run_stream(request.prompt, deps=deps) as result:
            async for chunk in stream_agent_response(result):
                yield chunk

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
