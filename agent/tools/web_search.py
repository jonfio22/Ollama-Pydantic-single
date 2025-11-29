"""Web search tool using DuckDuckGo."""
from pydantic_ai import RunContext


async def web_search(ctx: RunContext[dict], query: str, max_results: int = 5) -> str:
    """
    Search the web for information.

    Args:
        ctx: Run context with dependencies
        query: Search query string
        max_results: Maximum number of results to return (default: 5)

    Returns:
        Formatted search results with titles, URLs, and snippets
    """
    from duckduckgo_search import AsyncDDGS

    try:
        async with AsyncDDGS() as ddgs:
            results = [r async for r in ddgs.text(query, max_results=max_results)]

        if not results:
            return "No results found for your query."

        formatted = []
        for i, result in enumerate(results, 1):
            formatted.append(
                f"{i}. **{result['title']}**\n"
                f"   URL: {result['href']}\n"
                f"   {result['body']}\n"
            )

        return "\n".join(formatted)

    except Exception as e:
        return f"Search error: {str(e)}"
