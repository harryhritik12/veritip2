import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # Database Configuration
    DATABASE_URL: str = Field("sqlite:///./veritip.db", validation_alias="DATABASE_URL")
    
    # Vector DB (ChromaDB) Configuration
    CHROMA_PERSIST_DIRECTORY: str = Field("./chroma_db", validation_alias="CHROMA_PERSIST_DIRECTORY")
    
    # LLM Configuration
    GEMINI_API_KEY: str = Field("", validation_alias="GEMINI_API_KEY")
    GEMINI_MODEL: str = Field("gemini-2.5-flash", validation_alias="GEMINI_MODEL")
    
    # Telegram Configuration (optional)
    TELEGRAM_API_ID: str = Field("", validation_alias="TELEGRAM_API_ID")
    TELEGRAM_API_HASH: str = Field("", validation_alias="TELEGRAM_API_HASH")
    TELEGRAM_SESSION_NAME: str = Field("veritip_listener", validation_alias="TELEGRAM_SESSION_NAME")
    
    # WhatsApp Configuration (optional)
    WHATSAPP_TOKEN: str = Field("", validation_alias="WHATSAPP_TOKEN")
    WHATSAPP_VERIFY_TOKEN: str = Field("veritip_verify_token", validation_alias="WHATSAPP_VERIFY_TOKEN")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

# Instantiate settings
settings = Settings()
