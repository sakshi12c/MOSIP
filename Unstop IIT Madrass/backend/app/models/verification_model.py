"""
Data Models for Verification API
"""

from pydantic import BaseModel
from typing import Dict, List, Any

class VerificationRequest(BaseModel):
    form_data: Dict[str, str]
    
    class Config:
        json_schema_extra = {
            "example": {
                "form_data": {
                    "name": "John Doe",
                    "id_number": "123456",
                    "date_of_birth": "01/01/1990"
                }
            }
        }

class FieldComparison(BaseModel):
    field_name: str
    extracted_value: str
    submitted_value: str
    similarity_score: float
    is_match: bool
    match_status: str

class Mismatch(BaseModel):
    field: str
    expected: str
    received: str
    score: float

class VerificationResponse(BaseModel):
    success: bool
    overall_match_score: float
    is_verified: bool
    field_comparisons: List[FieldComparison]
    mismatches: List[Mismatch]
    message: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "overall_match_score": 0.95,
                "is_verified": True,
                "field_comparisons": [
                    {
                        "field_name": "name",
                        "extracted_value": "John Doe",
                        "submitted_value": "John Doe",
                        "similarity_score": 1.0,
                        "is_match": True,
                        "match_status": "MATCH"
                    }
                ],
                "mismatches": [],
                "message": "Verification successful. All 3 fields matched."
            }
        }