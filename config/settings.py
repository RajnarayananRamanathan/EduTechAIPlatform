import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # API Keys
    openai_api_key: Optional[str] = None
    huggingface_api_key: Optional[str] = None
    
    # Application Settings
    app_name: str = "EdTech AI Learning Assistant"
    app_version: str = "1.0.0"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Model Settings
    openai_model: str = "gpt-3.5-turbo"
    max_tokens: int = 1000
    temperature: float = 0.7
    
    # Hugging Face Models
    summarization_model: str = "facebook/bart-large-cnn"
    qa_model: str = "distilbert-base-cased-distilled-squad"
    image_classification_model: str = "microsoft/resnet-50"
    handwriting_model: str = "microsoft/trocr-base-handwritten"
    
    # File Upload Settings
    max_file_size: int = 10 * 1024 * 1024  # 10MB
    allowed_extensions: set = {".txt", ".pdf", ".docx", ".jpg", ".jpeg", ".png"}
    
    # Monitoring Settings
    metrics_enabled: bool = True
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()