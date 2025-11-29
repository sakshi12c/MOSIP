"""
Configuration Settings
"""

from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    # Application Settings
    APP_NAME: str = "OCR Text Extraction and Verification"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Server Settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # File Upload Settings
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10 MB
    ALLOWED_EXTENSIONS: List[str] = ["pdf", "png", "jpg", "jpeg", "tiff"]
    UPLOAD_DIR: str = "uploads"
    
    # OCR Settings
    TESSERACT_CMD: str = "/usr/bin/tesseract"  # Adjust based on your system
    OCR_LANGUAGE: str = "eng"  # Default language
    OCR_CONFIDENCE_THRESHOLD: float = 60.0
    
    # Verification Settings
    SIMILARITY_THRESHOLD: float = 0.85  # 85% similarity for match
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()