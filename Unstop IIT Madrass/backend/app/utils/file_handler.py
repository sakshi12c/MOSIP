"""
File Upload and Validation Handler
"""

from fastapi import UploadFile
import os
import shutil
from typing import Optional
from app.config import settings

class FileHandler:
    def __init__(self):
        self.upload_dir = settings.UPLOAD_DIR
        self.max_size = settings.MAX_UPLOAD_SIZE
        self.allowed_extensions = settings.ALLOWED_EXTENSIONS
        
        # Create upload directory if doesn't exist
        os.makedirs(self.upload_dir, exist_ok=True)
    
    def validate_file(self, file: UploadFile) -> bool:
        """
        Validate uploaded file
        
        Args:
            file: UploadFile object
            
        Returns:
            True if valid
            
        Raises:
            ValueError: If validation fails
        """
        # Check file extension
        file_ext = file.filename.split('.')[-1].lower()
        if file_ext not in self.allowed_extensions:
            raise ValueError(
                f"Invalid file type. Allowed types: {', '.join(self.allowed_extensions)}"
            )
        
        return True
    
    async def save_upload(self, file: UploadFile, file_id: str) -> str:
        """
        Save uploaded file to disk
        
        Args:
            file: UploadFile object
            file_id: Unique identifier for the file
            
        Returns:
            Path to saved file
        """
        file_ext = file.filename.split('.')[-1].lower()
        file_name = f"{file_id}.{file_ext}"
        file_path = os.path.join(self.upload_dir, file_name)
        
        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        return file_path
    
    def cleanup_file(self, file_path: str) -> None:
        """
        Delete temporary file
        
        Args:
            file_path: Path to file to delete
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"Warning: Could not delete file {file_path}: {str(e)}")