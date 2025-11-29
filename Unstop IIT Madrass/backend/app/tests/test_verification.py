"""
Unit Tests for Data Verification API
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
import os
import json
from io import BytesIO

client = TestClient(app)

class TestVerificationAPI:
    
    def test_verify_exact_match(self):
        """Test verification with exact matching data"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                # First extract to get the correct values
                extract_response = client.post(
                    "/api/extract",
                    files={"file": ("test.jpg", f, "image/jpeg")}
                )
            
            if extract_response.status_code == 200:
                extracted_data = extract_response.json()
                structured_fields = extracted_data["structured_fields"]
                
                # Now verify with the same data
                with open(test_file_path, "rb") as f:
                    verify_response = client.post(
                        "/api/verify",
                        files={"file": ("test.jpg", f, "image/jpeg")},
                        data={"form_data": json.dumps(structured_fields)}
                    )
                
                assert verify_response.status_code == 200
                verify_data = verify_response.json()
                assert verify_data["success"] == True
                assert verify_data["is_verified"] == True
                assert verify_data["overall_match_score"] >= 0.85
    
    def test_verify_partial_match(self):
        """Test verification with partial matching data"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            form_data = {
                "name": "John Do",  # Slightly different
                "id_number": "123456"
            }
            
            with open(test_file_path, "rb") as f:
                response = client.post(
                    "/api/verify",
                    files={"file": ("test.jpg", f, "image/jpeg")},
                    data={"form_data": json.dumps(form_data)}
                )
            
            if response.status_code == 200:
                data = response.json()
                assert data["success"] == True
                assert "overall_match_score" in data
                assert "field_comparisons" in data
    
    def test_verify_complete_mismatch(self):
        """Test verification with completely different data"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            form_data = {
                "name": "Jane Smith",
                "id_number": "999999"
            }
            
            with open(test_file_path, "rb") as f:
                response = client.post(
                    "/api/verify",
                    files={"file": ("test.jpg", f, "image/jpeg")},
                    data={"form_data": json.dumps(form_data)}
                )
            
            if response.status_code == 200:
                data = response.json()
                assert data["success"] == True
                assert data["is_verified"] == False
                assert len(data["mismatches"]) > 0
    
    def test_verify_invalid_json(self):
        """Test verification with invalid JSON format"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                response = client.post(
                    "/api/verify",
                    files={"file": ("test.jpg", f, "image/jpeg")},
                    data={"form_data": "invalid json string"}
                )
            
            assert response.status_code == 400
            assert "detail" in response.json()
    
    def test_verify_no_form_data(self):
        """Test verification without form data"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                response = client.post(
                    "/api/verify",
                    files={"file": ("test.jpg", f, "image/jpeg")}
                )
            
            assert response.status_code == 422  # Missing required field
    
    def test_verify_response_structure(self):
        """Test that verification response has correct structure"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            form_data = {"name": "Test User"}
            
            with open(test_file_path, "rb") as f:
                response = client.post(
                    "/api/verify",
                    files={"file": ("test.jpg", f, "image/jpeg")},
                    data={"form_data": json.dumps(form_data)}
                )
            
            if response.status_code == 200:
                data = response.json()
                
                required_fields = [
                    "success", "overall_match_score", "is_verified",
                    "field_comparisons", "mismatches", "message"
                ]
                
                for field in required_fields:
                    assert field in data, f"Missing field: {field}"
                
                # Check data types
                assert isinstance(data["success"], bool)
                assert isinstance(data["overall_match_score"], (int, float))
                assert isinstance(data["is_verified"], bool)
                assert isinstance(data["field_comparisons"], list)
                assert isinstance(data["mismatches"], list)
                assert isinstance(data["message"], str)


class TestVerificationService:
    
    def test_similarity_calculation_exact_match(self):
        """Test similarity calculation for exact match"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        similarity = service._calculate_similarity("John Doe", "John Doe")
        
        assert similarity == 1.0
    
    def test_similarity_calculation_partial_match(self):
        """Test similarity calculation for partial match"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        similarity = service._calculate_similarity("John Doe", "John Do")
        
        assert 0.8 <= similarity < 1.0
    
    def test_similarity_calculation_no_match(self):
        """Test similarity calculation for no match"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        similarity = service._calculate_similarity("John Doe", "Jane Smith")
        
        assert similarity < 0.5
    
    def test_similarity_case_insensitive(self):
        """Test that similarity comparison is case insensitive"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        similarity = service._calculate_similarity("JOHN DOE", "john doe")
        
        assert similarity >= 0.95  # Should be very high
    
    def test_similarity_whitespace_handling(self):
        """Test that extra whitespace is handled"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        similarity = service._calculate_similarity("John  Doe", "John Doe")
        
        assert similarity >= 0.95
    
    def test_verify_fields_all_match(self):
        """Test field verification with all matches"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        
        extracted = {
            "name": "John Doe",
            "id_number": "123456"
        }
        
        submitted = {
            "name": "John Doe",
            "id_number": "123456"
        }
        
        result = service.verify_fields(extracted, submitted)
        
        assert result["is_verified"] == True
        assert result["overall_score"] >= 0.85
        assert len(result["mismatches"]) == 0
    
    def test_verify_fields_some_mismatch(self):
        """Test field verification with some mismatches"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        
        extracted = {
            "name": "John Doe",
            "id_number": "123456"
        }
        
        submitted = {
            "name": "John Doe",
            "id_number": "654321"  # Different
        }
        
        result = service.verify_fields(extracted, submitted)
        
        assert len(result["mismatches"]) > 0
        assert any(m["field"] == "id_number" for m in result["mismatches"])
    
    def test_verify_fields_empty_extracted(self):
        """Test verification when extracted field is empty"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        
        extracted = {
            "name": "",
            "id_number": "123456"
        }
        
        submitted = {
            "name": "John Doe",
            "id_number": "123456"
        }
        
        result = service.verify_fields(extracted, submitted)
        
        # Should handle empty fields gracefully
        assert "field_results" in result
    
    def test_normalize_text(self):
        """Test text normalization"""
        from app.services.verification_service import VerificationService
        
        service = VerificationService()
        
        # Test case conversion
        normalized = service._normalize_text("JOHN DOE")
        assert normalized == "john doe"
        
        # Test whitespace removal
        normalized = service._normalize_text("John  Doe")
        assert "  " not in normalized
        
        # Test special character removal
        normalized = service._normalize_text("John@#Doe")
        assert "@" not in normalized
        assert "#" not in normalized


class TestIntegrationVerification:
    
    def test_end_to_end_verification_flow(self):
        """Test complete verification flow"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            # Step 1: Extract
            with open(test_file_path, "rb") as f:
                extract_response = client.post(
                    "/api/extract",
                    files={"file": ("test.jpg", f, "image/jpeg")}
                )
            
            assert extract_response.status_code == 200
            extracted = extract_response.json()
            
            # Step 2: Verify with extracted data
            with open(test_file_path, "rb") as f:
                verify_response = client.post(
                    "/api/verify",
                    files={"file": ("test.jpg", f, "image/jpeg")},
                    data={"form_data": json.dumps(extracted["structured_fields"])}
                )
            
            assert verify_response.status_code == 200
            verified = verify_response.json()
            
            # Step 3: Check verification passed
            assert verified["is_verified"] == True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])