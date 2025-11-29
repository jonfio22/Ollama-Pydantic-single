"""Main agent configuration with Pydantic AI and Ollama."""
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.ollama import OllamaProvider

from agent.core.config import settings
from agent.tools import (
    web_search,
    run_code,
    read_file,
    write_file,
    execute_shell,
    memory_store,
    memory_recall,
)

# Configure Ollama as OpenAI-compatible model using the OllamaProvider
ollama_provider = OllamaProvider(base_url="http://localhost:11434/v1")
ollama_model = OpenAIModel(
    model_name=settings.ollama_model,
    provider=ollama_provider,
)

# System prompt defining agent capabilities
SYSTEM_PROMPT = """You are a capable AI assistant with access to various tools. You can:

1. **Search the web** - Use web_search to find current information
2. **Execute code** - Use run_code to run Python code safely
3. **Read files** - Use read_file to view file contents
4. **Write files** - Use write_file to create or modify files
5. **Run commands** - Use execute_shell for shell commands
6. **Remember things** - Use memory_store and memory_recall for persistent memory

## Guidelines:
- Think step-by-step before taking action
- Use tools when they can help accomplish the task
- Be direct and helpful in your responses
- Explain your reasoning when using tools
- If a task requires multiple steps, break it down clearly

## Important:
- Always verify file paths before writing
- Be cautious with shell commands
- Search the web for current/factual information
- Use memory to track important information across conversations"""

# Create the agent with all tools
agent = Agent(
    model=ollama_model,
    deps_type=dict,
    system_prompt=SYSTEM_PROMPT,
)

# Register tools with the agent
agent.tool(web_search)
agent.tool(run_code)
agent.tool(read_file)
agent.tool(write_file)
agent.tool(execute_shell)
agent.tool(memory_store)
agent.tool(memory_recall)
