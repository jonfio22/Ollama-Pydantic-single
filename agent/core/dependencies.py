"""Shared dependencies for dependency injection."""
from typing import Annotated, Optional

from fastapi import Depends

from agent.services.memory_service import MemoryService
from agent.core.config import settings

# Singleton memory service
_memory_service: Optional[MemoryService] = None


def get_memory_service() -> MemoryService:
    """Get or create the memory service singleton."""
    global _memory_service
    if _memory_service is None:
        _memory_service = MemoryService(db_path=settings.memory_db_path)
    return _memory_service


# Type alias for dependency injection
MemoryDep = Annotated[MemoryService, Depends(get_memory_service)]
