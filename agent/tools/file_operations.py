"""File read and write tools."""
from pathlib import Path
import aiofiles
from pydantic_ai import RunContext


async def read_file(ctx: RunContext[dict], file_path: str) -> str:
    """
    Read contents of a file.

    Args:
        ctx: Run context with dependencies
        file_path: Path to the file to read

    Returns:
        File contents or error message
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return f"Error: File not found: {file_path}"

        if not path.is_file():
            return f"Error: Path is not a file: {file_path}"

        # Check file size (limit to 10MB by default)
        size_mb = path.stat().st_size / (1024 * 1024)
        if size_mb > 10:
            return f"Error: File too large ({size_mb:.1f} MB). Max 10 MB."

        async with aiofiles.open(file_path, "r", encoding="utf-8") as f:
            content = await f.read()

        return f"**File: {file_path}**\n\n```\n{content}\n```"

    except UnicodeDecodeError:
        return f"Error: Cannot read binary file: {file_path}"
    except Exception as e:
        return f"Read error: {str(e)}"


async def write_file(ctx: RunContext[dict], file_path: str, content: str) -> str:
    """
    Write content to a file.

    Args:
        ctx: Run context with dependencies
        file_path: Path to the file to write
        content: Content to write to the file

    Returns:
        Success message or error
    """
    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        async with aiofiles.open(file_path, "w", encoding="utf-8") as f:
            await f.write(content)

        return f"Successfully wrote {len(content)} characters to {file_path}"

    except Exception as e:
        return f"Write error: {str(e)}"
