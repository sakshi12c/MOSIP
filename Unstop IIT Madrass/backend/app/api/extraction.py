"""
API 1: OCR Extraction Endpoint
Extracts text from uploaded documents and returns structured data
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict, Any
import os
import uuid
from datetime import datetime

from app.services.ocr_service import OCRService
from app.utils.file_handler import FileHandler
from app.models.extraction_model import ExtractionResponse

router = APIRouter()
ocr_service = OCRService()
file_handler = FileHandler()

@router.post("/extract", response_model=ExtractionResponse)
async def extract_text(file: UploadFile = File(...)):
    """
    Extract text from uploaded document (PDF/Image)
    
    Args:
        file: Uploaded document file
        
    Returns:
        Extracted text and structured fields
    """
    try:
        # Validate file
        file_handler.validate_file(file)
        
        # Save uploaded file temporarily
        file_id = str(uuid.uuid4())
        file_path = await file_handler.save_upload(file, file_id)
        
        # Perform OCR extraction
        extraction_result = await ocr_service.extract_text(file_path)
        
        # Clean up temporary file
        file_handler.cleanup_file(file_path)
        
        # Prepare response
        response = ExtractionResponse(
            success=True,
            file_id=file_id,
            file_name=file.filename,
            extracted_text=extraction_result["raw_text"],
            structured_fields=extraction_result["fields"],
            confidence_score=extraction_result["confidence"],
            timestamp=datetime.utcnow().isoformat()
        )
        
        return response
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Extraction failed: {str(e)}")