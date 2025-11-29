"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agent.api import router
from agent.core.config import settings

app = FastAPI(
    title="Qwen Agent API",
    description="Single-agent system with Pydantic AI + Ollama (qwen2.5:32b)",
    version="1.0.0",
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(router)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "model": settings.ollama_model,
    }


@app.get("/")
async def root():
    """Root endpoint with API info."""
    return {
        "name": "Qwen Agent API",
        "version": "1.0.0",
        "endpoints": {
            "chat": "/api/v1/chat",
            "stream": "/api/v1/chat/stream",
            "health": "/health",
        },
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True,
    )
