# System Architecture Documentation

## Overview

The OCR Text Extraction and Verification system is built using a modern three-tier architecture separating the presentation layer, business logic, and data processing.

## Architecture Layers

### 1. Presentation Layer (Frontend)
- **Technology**: React.js with Tailwind CSS
- **Purpose**: User interface for file upload, data display, and verification
- **Components**:
  - File upload interface
  - Extraction results display
  - Verification form
  - Results visualization

### 2. Application Layer (Backend API)
- **Technology**: Python FastAPI
- **Purpose**: Business logic and API endpoints
- **Components**:
  - REST API endpoints
  - Request validation
  - Response formatting
  - Error handling

### 3. Processing Layer (OCR Services)
- **Technology**: Tesseract OCR, OpenCV
- **Purpose**: Document processing and text extraction
- **Components**:
  - Image preprocessing
  - OCR text extraction
  - Text parsing and structuring
  - Data comparison and verification

## System Components

### Frontend Components

```
┌─────────────────────────────────┐
│      React Application          │
├─────────────────────────────────┤
│  - File Upload Component        │
│  - Extraction Display           │
│  - Verification Form            │
│  - Results Display              │
└─────────────────────────────────┘
           │
           │ HTTP/REST
           ▼
```

### Backend API

```
┌─────────────────────────────────┐
│      FastAPI Server             │
├─────────────────────────────────┤
│  API Endpoints:                 │
│  - POST /api/extract            │
│  - POST /api/verify             │
│  - GET  /health                 │
└─────────────────────────────────┘
           │
           │
           ▼
┌─────────────────────────────────┐
│      Service Layer              │
├─────────────────────────────────┤
│  - OCR Service                  │
│  - Verification Service         │
│  - Preprocessing Service        │
└─────────────────────────────────┘
           │
           │
           ▼
┌─────────────────────────────────┐
│      OCR Engine                 │
├─────────────────────────────────┤
│  - Tesseract OCR                │
│  - OpenCV Processing            │
│  - Text Parser                  │
└─────────────────────────────────┘
```

## Data Flow

### Extraction Flow

1. User uploads document (PDF/Image)
2. Frontend sends file to `/api/extract`
3. Backend validates file
4. Image preprocessing (if needed)
5. OCR extraction using Tesseract
6. Text parsing into structured fields
7. Response with extracted data and confidence score
8. Frontend displays results

### Verification Flow

1. User uploads document and enters form data
2. Frontend sends both to `/api/verify`
3. Backend extracts text from document
4. Compares extracted fields with submitted fields
5. Calculates similarity scores using:
   - Levenshtein distance
   - Sequence matching
6. Generates verification report
7. Frontend displays comparison results

## Technology Stack

### Backend
- **Framework**: FastAPI 0.104.1
- **OCR Engine**: Tesseract OCR
- **Image Processing**: OpenCV, Pillow
- **Text Processing**: python-Levenshtein
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18
- **Routing**: React Router
- **HTTP Client**: Axios
- **Styling**: Tailwind CSS
- **Build Tool**: Vite

## Security Considerations

1. **File Validation**: Only allowed file types (PDF, JPG, PNG, TIFF)
2. **Size Limits**: Maximum 10MB upload size
3. **Temporary Storage**: Files deleted after processing
4. **Input Sanitization**: All inputs validated
5. **CORS Configuration**: Controlled origins

## Performance Optimization

1. **Image Preprocessing**: Enhances OCR accuracy
2. **Async Processing**: Non-blocking API operations
3. **Temporary File Cleanup**: Automatic deletion
4. **Caching**: Can be implemented for repeated documents

## Scalability

### Current Design
- Single server deployment
- Synchronous processing
- In-memory operations

### Future Enhancements
- Load balancing for multiple instances
- Queue-based processing for large batches
- Database for audit logs
- Caching layer for common documents

## Error Handling

1. **File Upload Errors**: Invalid format, size exceeded
2. **OCR Errors**: Poor quality images, unsupported language
3. **Verification Errors**: Missing fields, format mismatch
4. **Server Errors**: Proper error codes and messages

## Deployment Architecture

```
┌─────────────────────────────────┐
│       Load Balancer             │
│      (Optional - Future)        │
└─────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│      Frontend Server            │
│      (Nginx/Apache)             │
└─────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│      Backend API Server         │
│      (Uvicorn + FastAPI)        │
└─────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────┐
│      OCR Processing             │
│      (Tesseract)                │
└─────────────────────────────────┘
```

## Monitoring and Logging

- Request/Response logging
- Error tracking
- Performance metrics
- API usage statistics

## Conclusion

The architecture is designed for:
- Ease of development
- Clear separation of concerns
- Scalability
- Maintainability
- Performance