"""Code execution tool with sandboxing."""
from pydantic_ai import RunContext
from agent.services.code_executor import execute_python_code


async def run_code(ctx: RunContext[dict], code: str) -> str:
    """
    Execute Python code in a sandboxed environment.

    Args:
        ctx: Run context with dependencies
        code: Python code to execute

    Returns:
        Code execution output (stdout/stderr) or error message
    """
    try:
        result = await execute_python_code(code, timeout=30)

        output_parts = []
        if result.stdout:
            output_parts.append(f"Output:\n{result.stdout}")
        if result.stderr:
            output_parts.append(f"Errors:\n{result.stderr}")
        if result.return_code != 0:
            output_parts.append(f"Exit code: {result.return_code}")

        if not output_parts:
            return "Code executed successfully with no output."

        return "\n\n".join(output_parts)

    except TimeoutError as e:
        return f"Timeout: {str(e)}"
    except Exception as e:
        return f"Execution error: {str(e)}"
