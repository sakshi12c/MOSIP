"""
Verification Service - Data Comparison Logic
Compares extracted fields with submitted data and calculates match scores
"""

from typing import Dict, List, Any
from difflib import SequenceMatcher
import Levenshtein
import re

from app.config import settings

class VerificationService:
    def __init__(self):
        self.threshold = settings.SIMILARITY_THRESHOLD
    
    def verify_fields(
        self, 
        extracted_fields: Dict[str, str], 
        submitted_fields: Dict[str, str]
    ) -> Dict[str, Any]:
        """
        Compare extracted fields with submitted fields
        
        Args:
            extracted_fields: Fields extracted from OCR
            submitted_fields: Fields submitted by user
            
        Returns:
            Verification results with match scores
        """
        field_results = []
        mismatches = []
        total_score = 0
        field_count = 0
        
        # Compare each submitted field
        for field_name, submitted_value in submitted_fields.items():
            extracted_value = extracted_fields.get(field_name, "")
            
            # Calculate similarity score
            similarity = self._calculate_similarity(
                str(extracted_value), 
                str(submitted_value)
            )
            
            # Determine match status
            is_match = similarity >= self.threshold
            
            field_result = {
                "field_name": field_name,
                "extracted_value": extracted_value,
                "submitted_value": submitted_value,
                "similarity_score": round(similarity, 2),
                "is_match": is_match,
                "match_status": "MATCH" if is_match else "MISMATCH"
            }
            
            field_results.append(field_result)
            total_score += similarity
            field_count += 1
            
            # Track mismatches
            if not is_match:
                mismatches.append({
                    "field": field_name,
                    "expected": extracted_value,
                    "received": submitted_value,
                    "score": round(similarity, 2)
                })
        
        # Calculate overall score
        overall_score = round(total_score / field_count, 2) if field_count > 0 else 0.0
        is_verified = overall_score >= self.threshold
        
        # Generate message
        message = self._generate_message(is_verified, len(mismatches), field_count)
        
        return {
            "overall_score": overall_score,
            "is_verified": is_verified,
            "field_results": field_results,
            "mismatches": mismatches,
            "message": message
        }
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate similarity between two strings using multiple methods
        """
        # Normalize text
        text1 = self._normalize_text(text1)
        text2 = self._normalize_text(text2)
        
        # Handle empty strings
        if not text1 or not text2:
            return 0.0 if text1 != text2 else 1.0
        
        # Use multiple similarity measures and average them
        # 1. Levenshtein distance based similarity
        levenshtein_sim = 1 - (Levenshtein.distance(text1, text2) / max(len(text1), len(text2)))
        
        # 2. Sequence matcher
        sequence_sim = SequenceMatcher(None, text1, text2).ratio()
        
        # Average the scores
        final_score = (levenshtein_sim + sequence_sim) / 2
        
        return final_score
    
    def _normalize_text(self, text: str) -> str:
        """Normalize text for comparison"""
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        # Remove special characters except alphanumeric and spaces
        text = re.sub(r'[^a-z0-9\s]', '', text)
        return text
    
    def _generate_message(self, is_verified: bool, mismatch_count: int, total_fields: int) -> str:
        """Generate human-readable verification message"""
        if is_verified:
            return f"Verification successful. All {total_fields} fields matched."
        else:
            return f"Verification failed. {mismatch_count} out of {total_fields} fields did not match."