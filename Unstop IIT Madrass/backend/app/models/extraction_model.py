"""
Data Models for Extraction API
"""

from pydantic import BaseModel
from typing import Dict, Any, Optional

class ExtractionResponse(BaseModel):
    success: bool
    file_id: str
    file_name: str
    extracted_text: str
    structured_fields: Dict[str, str]
    confidence_score: float
    timestamp: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "file_id": "123e4567-e89b-12d3-a456-426614174000",
                "file_name": "id_card.jpg",
                "extracted_text": "John Doe\\nID: 123456\\nDOB: 01/01/1990",
                "structured_fields": {
                    "name": "John Doe",
                    "id_number": "123456",
                    "date_of_birth": "01/01/1990"
                },
                "confidence_score": 92.5,
                "timestamp": "2024-01-15T10:30:00"
            }
        }