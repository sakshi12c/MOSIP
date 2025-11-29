# OCR Text Extraction and Verification Backend

API backend for OCR text extraction and data verification.

## Prerequisites

- Python 3.8 or higher
- Tesseract OCR installed on your system
- pip package manager

## Installation

### 1. Install Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
sudo apt-get install libtesseract-dev
```

**MacOS:**
```bash
brew install tesseract
```

**Windows:**
Download and install from: https://github.com/UB-Mannheim/tesseract/wiki

### 2. Install Python Dependencies

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment

Copy `.env.example` to `.env` and update settings if needed.

```bash
cp .env.example .env
```

Update TESSERACT_CMD path in `.env` to match your installation.

## Running the Application

```bash
# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the server
python -m app.main
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: http://localhost:8000

API Documentation: http://localhost:8000/docs

## API Endpoints

### 1. OCR Extraction
**POST** `/api/extract`

Upload a document to extract text.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (PDF or image)

**Response:**
```json
{
  "success": true,
  "file_id": "uuid",
  "file_name": "document.pdf",
  "extracted_text": "raw text...",
  "structured_fields": {
    "name": "John Doe",
    "id_number": "123456"
  },
  "confidence_score": 92.5,
  "timestamp": "2024-01-15T10:30:00"
}
```

### 2. Data Verification
**POST** `/api/verify`

Verify form data against original document.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: 
  - file (original document)
  - form_data (JSON string of fields to verify)

**Response:**
```json
{
  "success": true,
  "overall_match_score": 0.95,
  "is_verified": true,
  "field_comparisons": [...],
  "mismatches": [],
  "message": "Verification successful"
}
```

## Testing

```bash
pytest app/tests/
```

## Project Structure

```
backend/
├── app/
│   ├── api/              # API endpoints
│   ├── services/         # Business logic
│   ├── models/           # Data models
│   ├── utils/            # Helper functions
│   └── tests/            # Unit tests
├── uploads/              # Temporary file storage
└── requirements.txt      # Python dependencies
```

## Troubleshooting

**Tesseract not found:**
- Ensure Tesseract is installed
- Update TESSERACT_CMD in .env with correct path

**Poor OCR accuracy:**
- Ensure document images are clear and high resolution
- Try preprocessing images before upload
- Adjust OCR_CONFIDENCE_THRESHOLD in .env

**File upload errors:**
- Check MAX_UPLOAD_SIZE setting
- Ensure UPLOAD_DIR exists and is writable