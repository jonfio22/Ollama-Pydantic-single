"""Application settings and configuration."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment."""

    # Ollama Configuration
    ollama_base_url: str = "http://localhost:11434/v1"
    ollama_model: str = "qwen2.5:32b"

    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # Memory Configuration
    memory_db_path: str = "./data/memory.db"

    # Tool Configuration
    enable_code_execution: bool = True
    code_execution_timeout: int = 30
    max_file_size_mb: int = 10

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
