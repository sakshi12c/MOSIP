# Test Cases and Scenarios

## Test Overview

This document outlines comprehensive test cases for the OCR Text Extraction and Verification system.

---

## Test Environment

- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- Test Data Location: `backend/sample_documents/`

---

## 1. API Endpoint Tests

### 1.1 Health Check Endpoint

**Test Case ID**: TC-001  
**Objective**: Verify health check endpoint  
**Endpoint**: `GET /health`

**Steps**:
1. Send GET request to `/health`

**Expected Result**:
- Status Code: 200
- Response: `{"status": "healthy"}`

**Test Command**:
```bash
curl http://localhost:8000/health
```

---

### 1.2 Extract Text - Valid PDF

**Test Case ID**: TC-002  
**Objective**: Extract text from valid PDF document  
**Endpoint**: `POST /api/extract`

**Test Data**: `sample_id_card.pdf`

**Steps**:
1. Upload valid PDF file
2. Verify response structure
3. Check confidence score

**Expected Result**:
- Status Code: 200
- Response contains: `extracted_text`, `structured_fields`, `confidence_score`
- Confidence score > 60

**Test Command**:
```bash
curl -X POST http://localhost:8000/api/extract \
  -F "file=@sample_documents/sample_id_card.pdf"
```

---

### 1.3 Extract Text - Valid Image

**Test Case ID**: TC-003  
**Objective**: Extract text from JPG image  
**Endpoint**: `POST /api/extract`

**Test Data**: `sample_form.jpg`

**Steps**:
1. Upload JPG image
2. Verify text extraction
3. Verify structured fields

**Expected Result**:
- Status Code: 200
- Extracted text not empty
- At least one structured field extracted

---

### 1.4 Extract Text - Invalid File Type

**Test Case ID**: TC-004  
**Objective**: Reject invalid file type  
**Endpoint**: `POST /api/extract`

**Test Data**: `test_file.txt`

**Steps**:
1. Upload unsupported file type (.txt)

**Expected Result**:
- Status Code: 400
- Error message: "Invalid file type"

---

### 1.5 Extract Text - File Too Large

**Test Case ID**: TC-005  
**Objective**: Reject files larger than 10MB  
**Endpoint**: `POST /api/extract`

**Test Data**: File > 10MB

**Steps**:
1. Upload file larger than 10MB

**Expected Result**:
- Status Code: 400 or 413
- Error message about file size

---

### 1.6 Verify Data - Exact Match

**Test Case ID**: TC-006  
**Objective**: Verify data with exact match  
**Endpoint**: `POST /api/verify`

**Test Data**:
- File: `sample_id_card.pdf`
- Form Data: `{"name": "John Doe", "id_number": "123456"}`

**Steps**:
1. Upload document
2. Submit matching form data
3. Verify response

**Expected Result**:
- Status Code: 200
- `is_verified`: true
- `overall_match_score` >= 0.85
- No mismatches

---

### 1.7 Verify Data - Partial Match

**Test Case ID**: TC-007  
**Objective**: Detect partial matches  
**Endpoint**: `POST /api/verify`

**Test Data**:
- File: `sample_id_card.pdf`
- Form Data: `{"name": "John Do", "id_number": "123456"}`

**Steps**:
1. Upload document
2. Submit slightly different data
3. Check mismatch detection

**Expected Result**:
- Status Code: 200
- `is_verified`: depends on threshold
- Similarity score calculated for each field
- Mismatches reported

---

### 1.8 Verify Data - Complete Mismatch

**Test Case ID**: TC-008  
**Objective**: Detect complete mismatches  
**Endpoint**: `POST /api/verify`

**Test Data**:
- File: `sample_id_card.pdf`
- Form Data: `{"name": "Jane Smith", "id_number": "999999"}`

**Steps**:
1. Upload document
2. Submit completely different data

**Expected Result**:
- Status Code: 200
- `is_verified`: false
- Low similarity scores
- All fields in mismatches array

---

### 1.9 Verify Data - Invalid JSON

**Test Case ID**: TC-009  
**Objective**: Reject invalid form data  
**Endpoint**: `POST /api/verify`

**Test Data**:
- File: Valid PDF
- Form Data: Invalid JSON string

**Steps**:
1. Upload document
2. Submit malformed JSON

**Expected Result**:
- Status Code: 400
- Error message: "Invalid JSON format"

---

## 2. OCR Quality Tests

### 2.1 High Quality Document

**Test Case ID**: TC-010  
**Objective**: Extract from high-quality scan  

**Test Data**: Clear, well-lit, high-resolution document

**Expected Result**:
- Confidence score > 85
- All text accurately extracted
- All fields correctly identified

---

### 2.2 Low Quality Document

**Test Case ID**: TC-011  
**Objective**: Handle low-quality scans  

**Test Data**: Blurry or low-resolution document

**Expected Result**:
- Confidence score 40-70
- Some text may be missing or incorrect
- System completes without errors

---

### 2.3 Skewed Document

**Test Case ID**: TC-012  
**Objective**: Handle rotated/skewed documents  

**Test Data**: Document at 5-10 degree angle

**Expected Result**:
- Preprocessing corrects skew
- Text still extracted
- Confidence score > 60

---

### 2.4 Multi-Page PDF

**Test Case ID**: TC-013  
**Objective**: Extract from multi-page document  

**Test Data**: 2-3 page PDF

**Expected Result**:
- All pages processed
- Combined text from all pages
- Fields from all pages extracted

---

## 3. Field Extraction Tests

### 3.1 Extract Name Field

**Test Case ID**: TC-014  
**Objective**: Correctly identify name fields  

**Test Data**: Document with "Name: John Doe"

**Expected Result**:
- `structured_fields` contains `name: "John Doe"`

---

### 3.2 Extract Date Fields

**Test Case ID**: TC-015  
**Objective**: Extract and format dates  

**Test Data**: Document with dates in various formats

**Expected Result**:
- Dates correctly extracted
- Common formats recognized (DD/MM/YYYY, MM-DD-YYYY)

---

### 3.3 Extract ID Numbers

**Test Case ID**: TC-016  
**Objective**: Extract alphanumeric ID numbers  

**Test Data**: Document with "ID: ABC123456"

**Expected Result**:
- `structured_fields` contains `id_number: "ABC123456"`

---

### 3.4 Extract Email

**Test Case ID**: TC-017  
**Objective**: Extract email addresses  

**Test Data**: Document with "Email: user@example.com"

**Expected Result**:
- `structured_fields` contains `email: "user@example.com"`

---

### 3.5 Extract Phone Numbers

**Test Case ID**: TC-018  
**Objective**: Extract phone numbers  

**Test Data**: Document with phone numbers

**Expected Result**:
- Phone numbers correctly extracted
- Various formats recognized

---

## 4. Verification Accuracy Tests

### 4.1 Similarity Threshold Test

**Test Case ID**: TC-019  
**Objective**: Verify threshold setting (85%)  

**Test Data**: Various similarity levels

**Test Scenarios**:
- 100% match → MATCH
- 90% match → MATCH
- 80% match → MISMATCH
- 50% match → MISMATCH

---

### 4.2 Case Insensitive Comparison

**Test Case ID**: TC-020  
**Objective**: Handle case differences  

**Test Data**:
- Extracted: "JOHN DOE"
- Submitted: "john doe"

**Expected Result**:
- Should match (case-insensitive comparison)

---

### 4.3 Whitespace Handling

**Test Case ID**: TC-021  
**Objective**: Handle extra whitespace  

**Test Data**:
- Extracted: "John  Doe"
- Submitted: "John Doe"

**Expected Result**:
- Should match (whitespace normalized)

---

## 5. Frontend Integration Tests

### 5.1 File Upload UI

**Test Case ID**: TC-022  
**Objective**: Test file upload interface  

**Steps**:
1. Navigate to /extract
2. Drag and drop file
3. Click upload button

**Expected Result**:
- File accepted
- Upload indicator shown
- Results displayed after processing

---

### 5.2 Results Display

**Test Case ID**: TC-023  
**Objective**: Verify results are displayed correctly  

**Expected Result**:
- Extracted text shown
- Structured fields displayed
- Confidence score visible
- Copy buttons functional

---

### 5.3 Verification Form

**Test Case ID**: TC-024  
**Objective**: Test verification form functionality  

**Steps**:
1. Navigate to /verify
2. Upload document
3. Fill form fields
4. Submit verification

**Expected Result**:
- Form accepts input
- Verification runs
- Results displayed with match status

---

### 5.4 Error Handling UI

**Test Case ID**: TC-025  
**Objective**: Test error message display  

**Steps**:
1. Upload invalid file
2. Observe error message

**Expected Result**:
- User-friendly error message shown
- No application crash
- User can retry

---

## 6. Performance Tests

### 6.1 Response Time - Small File

**Test Case ID**: TC-026  
**Objective**: Measure response time for small files  

**Test Data**: < 1MB file

**Expected Result**:
- Response time < 5 seconds

---

### 6.2 Response Time - Large File

**Test Case ID**: TC-027  
**Objective**: Measure response time for large files  

**Test Data**: 8-10MB file

**Expected Result**:
- Response time < 15 seconds

---

### 6.3 Concurrent Requests

**Test Case ID**: TC-028  
**Objective**: Handle multiple simultaneous requests  

**Steps**:
1. Send 5 concurrent extraction requests

**Expected Result**:
- All requests processed successfully
- No timeouts or errors

---

## 7. Edge Cases

### 7.1 Empty Document

**Test Case ID**: TC-029  
**Objective**: Handle blank documents  

**Test Data**: Blank page

**Expected Result**:
- No crash
- Empty structured_fields
- Low confidence score

---

### 7.2 Document with Special Characters

**Test Case ID**: TC-030  
**Objective**: Handle special characters  

**Test Data**: Document with @#$%^&*

**Expected Result**:
- Special characters extracted correctly
- No encoding errors

---

### 7.3 Non-English Text (if supported)

**Test Case ID**: TC-031  
**Objective**: Handle non-English characters  

**Test Data**: Document with accented characters

**Expected Result**:
- Characters recognized if language supported
- Graceful degradation if not supported

---

## Test Execution Summary

### Manual Testing Checklist

- [ ] All API endpoints tested
- [ ] OCR quality verified with various documents
- [ ] Field extraction accuracy checked
- [ ] Verification logic validated
- [ ] Frontend UI tested
- [ ] Error handling verified
- [ ] Performance benchmarks met
- [ ] Edge cases handled

### Automated Testing

Run automated tests:
```bash
cd backend
pytest app/tests/
```

### Test Data Location

All test documents should be in:
```
backend/sample_documents/
├── sample_id_card.pdf
├── sample_form.jpg
├── sample_certificate.png
├── test_blank.pdf
└── test_multi_page.pdf
```

---

## Test Results Template

| Test ID | Status | Notes |
|---------|--------|-------|
| TC-001  | PASS   | Health check working |
| TC-002  | PASS   | PDF extraction successful |
| ...     | ...    | ... |

---

## Bug Tracking

Bugs should be reported with:
- Test Case ID
- Steps to reproduce
- Expected vs Actual result
- Screenshots/logs
- Severity (Critical/High/Medium/Low)