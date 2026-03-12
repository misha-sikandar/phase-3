"""
Configuration management for AI Todo Chatbot.

Loads environment variables and provides type-safe configuration access.
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: str
    
    # Google Gemini API
    gemini_api_key: str
    
    # Better Auth (Phase II)
    better_auth_secret: str
    better_auth_url: str = "http://localhost:3000"
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    project_name: str = "AI Todo Chatbot"
    
    # Database connection pool settings
    db_pool_size: int = 10
    db_max_overflow: int = 20
    
    class Config:
        env_file = ".env"
        case_sensitive = False
        extra = "ignore"  # Ignore extra env variables


# Global settings instance
settings = Settings()
