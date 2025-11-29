"""Streaming utilities for SSE responses."""
import json
from typing import AsyncIterator


async def stream_agent_response(result) -> AsyncIterator[str]:
    """
    Stream agent response as Server-Sent Events (SSE).

    Args:
        result: Pydantic AI streaming result

    Yields:
        SSE-formatted chunks
    """
    try:
        # Track last position to send only deltas
        last_text = ""
        tool_call_messages = {}

        # Stream responses to capture tool calls
        async for response in result.stream_responses():
            # Handle tool use in responses
            for event in response.all_messages():
                if hasattr(event, 'tool_name'):
                    # Tool call started
                    tool_name = event.tool_name
                    tool_input = event.tool_input if hasattr(event, 'tool_input') else {}

                    if tool_name not in tool_call_messages:
                        tool_call_messages[tool_name] = True
                        chunk = {
                            "type": "tool_start",
                            "tool_name": tool_name,
                            "tool_input": tool_input,
                        }
                        yield f"data: {json.dumps(chunk)}\n\n"
                elif hasattr(event, 'tool_result'):
                    # Tool result
                    chunk = {
                        "type": "tool_result",
                        "tool_name": getattr(event, 'tool_name', 'unknown'),
                        "tool_result": event.tool_result,
                    }
                    yield f"data: {json.dumps(chunk)}\n\n"

        # Stream text content
        async for text in result.stream_text():
            # Only send the new part (delta)
            if len(text) > len(last_text):
                delta = text[len(last_text):]
                chunk = {"type": "content", "data": delta}
                yield f"data: {json.dumps(chunk)}\n\n"
                last_text = text

        # Send completion event
        yield f"data: {json.dumps({'type': 'done'})}\n\n"

    except Exception as e:
        error = {"type": "error", "data": str(e)}
        yield f"data: {json.dumps(error)}\n\n"
