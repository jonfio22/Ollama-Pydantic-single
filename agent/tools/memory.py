"""Memory storage and recall tools."""
from pydantic_ai import RunContext
from agent.services.memory_service import MemoryService


async def memory_store(ctx: RunContext[dict], key: str, value: str) -> str:
    """
    Store information in memory for later retrieval.

    Args:
        ctx: Run context with dependencies (must include memory_service)
        key: Unique identifier for the memory
        value: Information to store

    Returns:
        Confirmation message
    """
    try:
        memory_service: MemoryService = ctx.deps["memory_service"]
        await memory_service.store(key, value)
        return f"Stored memory with key: '{key}'"
    except KeyError:
        return "Error: Memory service not available"
    except Exception as e:
        return f"Memory store error: {str(e)}"


async def memory_recall(ctx: RunContext[dict], key: str) -> str:
    """
    Recall previously stored information.

    Args:
        ctx: Run context with dependencies (must include memory_service)
        key: Unique identifier for the memory to recall

    Returns:
        Stored information or error if not found
    """
    try:
        memory_service: MemoryService = ctx.deps["memory_service"]
        value = await memory_service.recall(key)

        if value is None:
            # List available keys as a hint
            keys = await memory_service.list_keys()
            if keys:
                return f"No memory found for key: '{key}'\n\nAvailable keys: {', '.join(keys[:10])}"
            return f"No memory found for key: '{key}' (memory is empty)"

        return f"**Memory [{key}]:**\n{value}"
    except KeyError:
        return "Error: Memory service not available"
    except Exception as e:
        return f"Memory recall error: {str(e)}"
