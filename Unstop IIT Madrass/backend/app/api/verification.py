"""
API 2: Data Verification Endpoint
Compares extracted data with submitted data and provides confidence scores
"""

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Dict
import json

from app.services.verification_service import VerificationService
from app.services.ocr_service import OCRService
from app.utils.file_handler import FileHandler
from app.models.verification_model import VerificationRequest, VerificationResponse
import uuid

router = APIRouter()
verification_service = VerificationService()
ocr_service = OCRService()
file_handler = FileHandler()

@router.post("/verify", response_model=VerificationResponse)
async def verify_data(
    file: UploadFile = File(...),
    form_data: str = Form(...)
):
    """
    Verify form data against original document
    
    Args:
        file: Original scanned document
        form_data: JSON string of form fields to verify
        
    Returns:
        Verification results with confidence scores and mismatches
    """
    try:
        # Parse form data
        try:
            submitted_data = json.loads(form_data)
        except json.JSONDecodeError:
            raise ValueError("Invalid JSON format for form_data")
        
        # Validate and save file
        file_handler.validate_file(file)
        file_id = str(uuid.uuid4())
        file_path = await file_handler.save_upload(file, file_id)
        
        # Extract text from original document
        extraction_result = await ocr_service.extract_text(file_path)
        extracted_fields = extraction_result["fields"]
        
        # Perform verification
        verification_result = verification_service.verify_fields(
            extracted_fields=extracted_fields,
            submitted_fields=submitted_data
        )
        
        # Clean up
        file_handler.cleanup_file(file_path)
        
        # Prepare response
        response = VerificationResponse(
            success=True,
            overall_match_score=verification_result["overall_score"],
            is_verified=verification_result["is_verified"],
            field_comparisons=verification_result["field_results"],
            mismatches=verification_result["mismatches"],
            message=verification_result["message"]
        )
        
        return response
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Verification failed: {str(e)}")