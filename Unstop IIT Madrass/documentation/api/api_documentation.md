# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Currently, no authentication is required. Can be implemented for production.

---

## Endpoints

### 1. Health Check

Check if the API is running.

**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "healthy"
}
```

---

### 2. Extract Text (OCR Extraction API)

Extract text from uploaded document and return structured fields.

**Endpoint**: `POST /api/extract`

**Request Headers**:
```
Content-Type: multipart/form-data
```

**Request Body**:
- `file` (required): Document file (PDF, JPG, PNG, TIFF)
- Maximum file size: 10MB

**Example Request (curl)**:
```bash
curl -X POST http://localhost:8000/api/extract \
  -F "file=@/path/to/document.pdf"
```

**Success Response (200 OK)**:
```json
{
  "success": true,
  "file_id": "123e4567-e89b-12d3-a456-426614174000",
  "file_name": "id_card.jpg",
  "extracted_text": "John Doe\nID: 123456\nDOB: 01/01/1990",
  "structured_fields": {
    "name": "John Doe",
    "id_number": "123456",
    "date_of_birth": "01/01/1990"
  },
  "confidence_score": 92.5,
  "timestamp": "2024-01-15T10:30:00"
}
```

**Error Responses**:

400 Bad Request:
```json
{
  "detail": "Invalid file type. Allowed types: pdf, png, jpg, jpeg, tiff"
}
```

500 Internal Server Error:
```json
{
  "detail": "Extraction failed: [error message]"
}
```

---

### 3. Verify Data (Data Verification API)

Verify submitted form data against original document.

**Endpoint**: `POST /api/verify`

**Request Headers**:
```
Content-Type: multipart/form-data
```

**Request Body**:
- `file` (required): Original document file
- `form_data` (required): JSON string of fields to verify

**Example Request (curl)**:
```bash
curl -X POST http://localhost:8000/api/verify \
  -F "file=@/path/to/document.pdf" \
  -F 'form_data={"name":"John Doe","id_number":"123456","date_of_birth":"01/01/1990"}'
```

**Success Response (200 OK)**:
```json
{
  "success": true,
  "overall_match_score": 0.95,
  "is_verified": true,
  "field_comparisons": [
    {
      "field_name": "name",
      "extracted_value": "John Doe",
      "submitted_value": "John Doe",
      "similarity_score": 1.0,
      "is_match": true,
      "match_status": "MATCH"
    },
    {
      "field_name": "id_number",
      "extracted_value": "123456",
      "submitted_value": "123456",
      "similarity_score": 1.0,
      "is_match": true,
      "match_status": "MATCH"
    }
  ],
  "mismatches": [],
  "message": "Verification successful. All 2 fields matched."
}
```

**Partial Match Response**:
```json
{
  "success": true,
  "overall_match_score": 0.75,
  "is_verified": false,
  "field_comparisons": [...],
  "mismatches": [
    {
      "field": "date_of_birth",
      "expected": "01/01/1990",
      "received": "01-01-1990",
      "score": 0.95
    }
  ],
  "message": "Verification failed. 1 out of 3 fields did not match."
}
```

**Error Responses**:

400 Bad Request:
```json
{
  "detail": "Invalid JSON format for form_data"
}
```

500 Internal Server Error:
```json
{
  "detail": "Verification failed: [error message]"
}
```

---

## Data Models

### ExtractionResponse

| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Request success status |
| file_id | string | Unique file identifier |
| file_name | string | Original filename |
| extracted_text | string | Raw extracted text |
| structured_fields | object | Key-value pairs of extracted fields |
| confidence_score | float | OCR confidence (0-100) |
| timestamp | string | ISO timestamp |

### VerificationResponse

| Field | Type | Description |
|-------|------|-------------|
| success | boolean | Request success status |
| overall_match_score | float | Overall similarity (0-1) |
| is_verified | boolean | Verification passed/failed |
| field_comparisons | array | Detailed field comparisons |
| mismatches | array | List of mismatched fields |
| message | string | Human-readable result |

### FieldComparison

| Field | Type | Description |
|-------|------|-------------|
| field_name | string | Field name |
| extracted_value | string | Value from document |
| submitted_value | string | Value from form |
| similarity_score | float | Match score (0-1) |
| is_match | boolean | Meets threshold |
| match_status | string | "MATCH" or "MISMATCH" |

---

## Error Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad Request (invalid input) |
| 413 | Payload Too Large (file > 10MB) |
| 415 | Unsupported Media Type |
| 500 | Internal Server Error |

---

## Rate Limiting

Currently no rate limiting. Can be implemented for production.

---

## Supported File Formats

- PDF (.pdf)
- JPEG (.jpg, .jpeg)
- PNG (.png)
- TIFF (.tiff, .tif)

Maximum file size: 10MB

---

## Confidence Score Interpretation

| Score Range | Quality |
|-------------|---------|
| 90-100 | Excellent |
| 80-89 | Good |
| 60-79 | Fair |
| < 60 | Poor (may need manual review) |

---

## Similarity Threshold

Default threshold for match: **0.85 (85%)**

Fields with similarity >= 85% are considered matches.

---

## Testing

Interactive API documentation available at:
```
http://localhost:8000/docs
```

This provides a Swagger UI for testing all endpoints.

---

## Example Integration

### JavaScript (Axios)

```javascript
const formData = new FormData();
formData.append('file', fileObject);

// Extraction
const extractResponse = await axios.post(
  'http://localhost:8000/api/extract',
  formData
);

// Verification
const verifyData = { name: "John Doe", id: "123" };
const verifyFormData = new FormData();
verifyFormData.append('file', fileObject);
verifyFormData.append('form_data', JSON.stringify(verifyData));

const verifyResponse = await axios.post(
  'http://localhost:8000/api/verify',
  verifyFormData
);
```

### Python (requests)

```python
import requests

# Extraction
with open('document.pdf', 'rb') as f:
    files = {'file': f}
    response = requests.post(
        'http://localhost:8000/api/extract',
        files=files
    )

# Verification
with open('document.pdf', 'rb') as f:
    files = {'file': f}
    data = {'form_data': '{"name":"John Doe"}'}
    response = requests.post(
        'http://localhost:8000/api/verify',
        files=files,
        data=data
    )
```