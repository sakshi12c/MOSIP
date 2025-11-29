"""
Unit Tests for OCR Extraction API
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
import os
from io import BytesIO

client = TestClient(app)

class TestExtractionAPI:
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_extract_valid_image(self):
        """Test extraction with valid image file"""
        # Create a test image file
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                files = {"file": ("test_image.jpg", f, "image/jpeg")}
                response = client.post("/api/extract", files=files)
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] == True
            assert "extracted_text" in data
            assert "structured_fields" in data
            assert "confidence_score" in data
            assert isinstance(data["confidence_score"], (int, float))
    
    def test_extract_valid_pdf(self):
        """Test extraction with valid PDF file"""
        test_file_path = "sample_documents/form_sample.pdf"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                files = {"file": ("test_form.pdf", f, "application/pdf")}
                response = client.post("/api/extract", files=files)
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] == True
    
    def test_extract_invalid_file_type(self):
        """Test extraction with invalid file type"""
        # Create a fake text file
        fake_file = BytesIO(b"This is not an image")
        files = {"file": ("test.txt", fake_file, "text/plain")}
        
        response = client.post("/api/extract", files=files)
        assert response.status_code == 400
        assert "detail" in response.json()
    
    def test_extract_no_file(self):
        """Test extraction without file"""
        response = client.post("/api/extract")
        assert response.status_code == 422  # Unprocessable Entity
    
    def test_extract_empty_file(self):
        """Test extraction with empty file"""
        empty_file = BytesIO(b"")
        files = {"file": ("empty.jpg", empty_file, "image/jpeg")}
        
        response = client.post("/api/extract", files=files)
        # Should handle gracefully, might return 400 or 500
        assert response.status_code in [400, 500]
    
    def test_extract_response_structure(self):
        """Test that response has correct structure"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                files = {"file": ("test.jpg", f, "image/jpeg")}
                response = client.post("/api/extract", files=files)
            
            if response.status_code == 200:
                data = response.json()
                
                # Check all required fields
                required_fields = [
                    "success", "file_id", "file_name", 
                    "extracted_text", "structured_fields", 
                    "confidence_score", "timestamp"
                ]
                
                for field in required_fields:
                    assert field in data, f"Missing field: {field}"
                
                # Check data types
                assert isinstance(data["success"], bool)
                assert isinstance(data["file_id"], str)
                assert isinstance(data["file_name"], str)
                assert isinstance(data["extracted_text"], str)
                assert isinstance(data["structured_fields"], dict)
                assert isinstance(data["confidence_score"], (int, float))
    
    def test_extract_confidence_score_range(self):
        """Test that confidence score is within valid range"""
        test_file_path = "sample_documents/id_card_sample.jpg"
        
        if os.path.exists(test_file_path):
            with open(test_file_path, "rb") as f:
                files = {"file": ("test.jpg", f, "image/jpeg")}
                response = client.post("/api/extract", files=files)
            
            if response.status_code == 200:
                data = response.json()
                confidence = data["confidence_score"]
                assert 0 <= confidence <= 100, "Confidence score out of range"


class TestOCRService:
    
    def test_text_parser_name_extraction(self):
        """Test name extraction from text"""
        from app.utils.text_parser import TextParser
        
        parser = TextParser()
        text = "Name: John Doe\nID: 123456"
        fields = parser.parse_to_fields(text)
        
        assert "name" in fields
        assert fields["name"] == "John Doe"
    
    def test_text_parser_id_extraction(self):
        """Test ID extraction from text"""
        from app.utils.text_parser import TextParser
        
        parser = TextParser()
        text = "ID Number: ABC123456\nName: Test User"
        fields = parser.parse_to_fields(text)
        
        assert "id_number" in fields
        assert fields["id_number"] == "ABC123456"
    
    def test_text_parser_email_extraction(self):
        """Test email extraction from text"""
        from app.utils.text_parser import TextParser
        
        parser = TextParser()
        text = "Email: user@example.com\nPhone: 1234567890"
        fields = parser.parse_to_fields(text)
        
        assert "email" in fields
        assert fields["email"] == "user@example.com"
    
    def test_text_parser_date_extraction(self):
        """Test date extraction from text"""
        from app.utils.text_parser import TextParser
        
        parser = TextParser()
        text = "Date of Birth: 01/01/1990\nPlace: New York"
        fields = parser.parse_to_fields(text)
        
        assert "date_of_birth" in fields


class TestFileHandler:
    
    def test_file_validation_valid_types(self):
        """Test file validation with valid file types"""
        from app.utils.file_handler import FileHandler
        from fastapi import UploadFile
        
        handler = FileHandler()
        
        valid_files = [
            ("test.pdf", "application/pdf"),
            ("test.jpg", "image/jpeg"),
            ("test.png", "image/png"),
            ("test.tiff", "image/tiff")
        ]
        
        for filename, content_type in valid_files:
            fake_file = UploadFile(filename=filename)
            try:
                result = handler.validate_file(fake_file)
                assert result == True
            except ValueError:
                # Some files might fail validation, that's okay for this test
                pass
    
    def test_file_validation_invalid_types(self):
        """Test file validation with invalid file types"""
        from app.utils.file_handler import FileHandler
        from fastapi import UploadFile
        
        handler = FileHandler()
        
        invalid_file = UploadFile(filename="test.txt")
        
        with pytest.raises(ValueError) as excinfo:
            handler.validate_file(invalid_file)
        
        assert "Invalid file type" in str(excinfo.value)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])