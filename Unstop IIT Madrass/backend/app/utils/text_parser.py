"""
Text Parser - Convert raw OCR text to structured fields
"""

import re
from typing import Dict
from datetime import datetime

class TextParser:
    def parse_to_fields(self, text: str) -> Dict[str, str]:
        """
        Parse raw text into structured fields
        
        Args:
            text: Raw extracted text
            
        Returns:
            Dictionary of field names and values
        """
        fields = {}
        
        # Extract common patterns
        fields.update(self._extract_dates(text))
        fields.update(self._extract_ids(text))
        fields.update(self._extract_names(text))
        fields.update(self._extract_emails(text))
        fields.update(self._extract_phones(text))
        fields.update(self._extract_addresses(text))
        
        return fields
    
    def _extract_names(self, text: str) -> Dict[str, str]:
        """Extract name fields"""
        result = {}
        
        # Look for "Name:" pattern
        name_pattern = r'(?:Name|NAME|Full Name|Full NAME)[\s:]+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)'
        match = re.search(name_pattern, text)
        if match:
            result['name'] = match.group(1).strip()
        
        return result
    
    def _extract_dates(self, text: str) -> Dict[str, str]:
        """Extract date fields"""
        result = {}
        
        # Common date patterns
        date_patterns = [
            r'(?:DOB|Date of Birth|Birth Date)[\s:]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'(?:Date|DATE)[\s:]+(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
            r'(\d{1,2}[/-]\d{1,2}[/-]\d{4})'
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, text)
            if match:
                result['date_of_birth'] = match.group(1).strip()
                break
        
        return result
    
    def _extract_ids(self, text: str) -> Dict[str, str]:
        """Extract ID numbers"""
        result = {}
        
        # ID patterns
        id_patterns = [
            r'(?:ID|Id|ID Number|ID No)[\s:]+([A-Z0-9]+)',
            r'(?:Number|No|NO)[\s:]+([A-Z0-9]+)'
        ]
        
        for pattern in id_patterns:
            match = re.search(pattern, text)
            if match:
                result['id_number'] = match.group(1).strip()
                break
        
        return result
    
    def _extract_emails(self, text: str) -> Dict[str, str]:
        """Extract email addresses"""
        result = {}
        
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(email_pattern, text)
        if match:
            result['email'] = match.group(0).strip()
        
        return result
    
    def _extract_phones(self, text: str) -> Dict[str, str]:
        """Extract phone numbers"""
        result = {}
        
        # Phone patterns
        phone_patterns = [
            r'(?:Phone|Tel|Mobile)[\s:]+(\+?\d{1,3}[-\s]?\d{3,4}[-\s]?\d{4,})',
            r'(\+?\d{10,})'
        ]
        
        for pattern in phone_patterns:
            match = re.search(pattern, text)
            if match:
                result['phone'] = match.group(1).strip()
                break
        
        return result
    
    def _extract_addresses(self, text: str) -> Dict[str, str]:
        """Extract address information"""
        result = {}
        
        # Simple address extraction (can be enhanced)
        address_pattern = r'(?:Address|ADDRESS)[\s:]+(.+?)(?:\n|$)'
        match = re.search(address_pattern, text, re.MULTILINE)
        if match:
            result['address'] = match.group(1).strip()
        
        return result