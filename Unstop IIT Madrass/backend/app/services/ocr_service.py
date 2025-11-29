"""
OCR Service - Text Extraction Logic
Uses Tesseract OCR for text extraction from images and PDFs
"""

import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import os
from typing import Dict, List, Any
import re

from app.services.preprocessing import ImagePreprocessor
from app.utils.text_parser import TextParser
from app.config import settings

class OCRService:
    def __init__(self):
        self.preprocessor = ImagePreprocessor()
        self.text_parser = TextParser()
        
        # Set Tesseract command path
        if hasattr(settings, 'TESSERACT_CMD'):
            pytesseract.pytesseract.tesseract_cmd = settings.TESSERACT_CMD
    
    async def extract_text(self, file_path: str) -> Dict[str, Any]:
        """
        Extract text from document and structure it
        
        Args:
            file_path: Path to uploaded file
            
        Returns:
            Dictionary containing raw text, structured fields, and confidence
        """
        try:
            # Determine file type
            file_ext = os.path.splitext(file_path)[1].lower()
            
            if file_ext == '.pdf':
                images = self._pdf_to_images(file_path)
            else:
                images = [Image.open(file_path)]
            
            # Extract text from all images/pages
            all_text = []
            all_data = []
            
            for img in images:
                # Preprocess image
                processed_img = self.preprocessor.enhance_image(img)
                
                # Extract text with confidence
                ocr_data = pytesseract.image_to_data(
                    processed_img,
                    lang=settings.OCR_LANGUAGE,
                    output_type=pytesseract.Output.DICT
                )
                
                # Extract plain text
                text = pytesseract.image_to_string(
                    processed_img,
                    lang=settings.OCR_LANGUAGE
                )
                
                all_text.append(text)
                all_data.append(ocr_data)
            
            # Combine text from all pages
            combined_text = "\n\n".join(all_text)
            
            # Calculate average confidence
            confidence = self._calculate_confidence(all_data)
            
            # Parse text into structured fields
            structured_fields = self.text_parser.parse_to_fields(combined_text)
            
            return {
                "raw_text": combined_text,
                "fields": structured_fields,
                "confidence": confidence
            }
            
        except Exception as e:
            raise Exception(f"OCR extraction failed: {str(e)}")
    
    def _pdf_to_images(self, pdf_path: str) -> List[Image.Image]:
        """Convert PDF pages to images"""
        try:
            images = convert_from_path(pdf_path)
            return images
        except Exception as e:
            raise Exception(f"PDF conversion failed: {str(e)}")
    
    def _calculate_confidence(self, ocr_data_list: List[Dict]) -> float:
        """Calculate average confidence from OCR data"""
        total_conf = 0
        count = 0
        
        for ocr_data in ocr_data_list:
            confidences = [
                int(conf) for conf in ocr_data['conf'] 
                if conf != '-1' and str(conf).isdigit()
            ]
            if confidences:
                total_conf += sum(confidences)
                count += len(confidences)
        
        if count == 0:
            return 0.0
        
        return round(total_conf / count, 2)