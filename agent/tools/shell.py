"""Shell command execution tool."""
import asyncio
from pydantic_ai import RunContext


async def execute_shell(ctx: RunContext[dict], command: str, timeout: int = 30) -> str:
    """
    Execute a shell command.

    Args:
        ctx: Run context with dependencies
        command: Shell command to execute
        timeout: Timeout in seconds (default: 30)

    Returns:
        Command output or error message
    """
    try:
        process = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        stdout, stderr = await asyncio.wait_for(
            process.communicate(), timeout=timeout
        )

        output_parts = []
        if stdout:
            output_parts.append(f"**stdout:**\n```\n{stdout.decode()}\n```")
        if stderr:
            output_parts.append(f"**stderr:**\n```\n{stderr.decode()}\n```")

        if not output_parts:
            return "Command completed with no output."

        return "\n\n".join(output_parts)

    except asyncio.TimeoutError:
        return f"Command timed out after {timeout} seconds"
    except Exception as e:
        return f"Shell error: {str(e)}"
