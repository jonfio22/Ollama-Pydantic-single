"""Core agent configuration and dependencies."""
from .config import settings
from .dependencies import get_memory_service

__all__ = ["settings", "get_memory_service"]
