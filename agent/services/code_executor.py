"""Safe Python code execution service."""
import asyncio
from dataclasses import dataclass


@dataclass
class ExecutionResult:
    """Result of code execution."""

    stdout: str
    stderr: str
    return_code: int


async def execute_python_code(code: str, timeout: int = 30) -> ExecutionResult:
    """
    Execute Python code in an isolated subprocess.

    Args:
        code: Python code to execute
        timeout: Maximum execution time in seconds

    Returns:
        ExecutionResult with stdout, stderr, and return code

    Raises:
        TimeoutError: If execution exceeds timeout
    """
    process = await asyncio.create_subprocess_exec(
        "python",
        "-c",
        code,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )

    try:
        stdout, stderr = await asyncio.wait_for(
            process.communicate(), timeout=timeout
        )
        return ExecutionResult(
            stdout=stdout.decode(),
            stderr=stderr.decode(),
            return_code=process.returncode or 0,
        )
    except asyncio.TimeoutError:
        process.kill()
        await process.wait()
        raise TimeoutError(f"Code execution exceeded {timeout} seconds")
