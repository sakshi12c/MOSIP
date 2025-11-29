# Workflow Documentation

## System Workflow Overview

This document describes the complete workflow of the OCR Text Extraction and Verification system.

---

## 1. Text Extraction Workflow

### User Perspective

1. User accesses the extraction page
2. User uploads a document (PDF or image)
3. System processes the document
4. User receives extracted text and structured fields
5. User can copy or download results

### Technical Flow

```
┌─────────────────┐
│  User uploads   │
│    document     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Frontend sends  │
│ file to backend │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ File validation │
│  - Type check   │
│  - Size check   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Save file to   │
│  temp storage   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Convert to image│
│ (if PDF)        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Preprocess image│
│  - Denoise      │
│  - Threshold    │
│  - Deskew       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Run Tesseract  │
│   OCR engine    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Parse text to  │
│ structured data │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Calculate conf- │
│ idence score    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Delete temp    │
│     file        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Return results  │
│  to frontend    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Display results │
│   to user       │
└─────────────────┘
```

### Detailed Steps

#### Step 1: File Upload
- User selects file via file picker or drag-and-drop
- Frontend validates file type and size client-side
- File is sent via FormData to backend API

#### Step 2: Backend Validation
- Server checks file extension
- Verifies file size is under 10MB
- Returns 400 error if validation fails

#### Step 3: Temporary Storage
- File saved with UUID filename
- Stored in `uploads/` directory
- Will be deleted after processing

#### Step 4: PDF Conversion
- If PDF, convert all pages to images
- Use pdf2image library
- Each page processed separately

#### Step 5: Image Preprocessing
- Convert to grayscale
- Apply denoising
- Adaptive thresholding
- Deskew if needed
- Enhance contrast and sharpness

#### Step 6: OCR Extraction
- Run Tesseract OCR on each image
- Extract raw text
- Get confidence scores for each word
- Combine results from all pages

#### Step 7: Text Parsing
- Apply regex patterns to extract fields
- Look for common patterns:
  - Name: [text]
  - ID: [alphanumeric]
  - Email: [email pattern]
  - Phone: [phone pattern]
  - Date: [date pattern]

#### Step 8: Response Generation
- Create structured response
- Include raw text and parsed fields
- Calculate average confidence score
- Add timestamp

#### Step 9: Cleanup
- Delete temporary file
- Free up storage space

#### Step 10: Display Results
- Frontend receives JSON response
- Display extracted text in textarea
- Show structured fields in form inputs
- Display confidence score with visual indicator

---

## 2. Data Verification Workflow

### User Perspective

1. User accesses verification page
2. User uploads original document
3. User enters form data to verify
4. System compares data with document
5. User receives verification results with match scores

### Technical Flow

```
┌─────────────────┐
│ User uploads    │
│ document + data │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Frontend sends  │
│ to backend API  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Validate inputs │
│  - File check   │
│  - JSON parse   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Extract text    │
│ from document   │
│ (same as above) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Compare fields  │
│  field by field │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Calculate       │
│ similarity      │
│ scores          │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Apply threshold │
│ (85% default)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Generate report │
│ with mismatches │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Return results  │
│  to frontend    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Display visual  │
│ comparison      │
└─────────────────┘
```

### Detailed Steps

#### Step 1: Input Collection
- User uploads original document
- User fills verification form
- Can add/remove fields dynamically
- Form data converted to JSON

#### Step 2: API Request
- FormData created with file and JSON string
- POST request to /api/verify
- Both file and form_data sent together

#### Step 3: Input Validation
- Validate file type and size
- Parse JSON form data
- Return 400 if JSON invalid
- Check required fields present

#### Step 4: Text Extraction
- Same extraction process as above
- Get structured fields from document
- Extract confidence scores

#### Step 5: Field Comparison
- Loop through each submitted field
- Find corresponding extracted field
- Compare values

#### Step 6: Similarity Calculation
- Normalize both strings (lowercase, trim)
- Calculate Levenshtein distance
- Calculate sequence similarity
- Average the two scores

#### Step 7: Match Determination
- Compare similarity to threshold (0.85)
- Mark as MATCH if >= threshold
- Mark as MISMATCH if < threshold
- Track all mismatches

#### Step 8: Overall Score
- Calculate average similarity across all fields
- Determine if verification passed
- Generate summary message

#### Step 9: Response Generation
- Create detailed comparison report
- Include field-by-field results
- List all mismatches
- Add overall status

#### Step 10: Visual Display
- Show pass/fail status with colors
- Display overall match score
- Show field-by-field comparison
- Highlight mismatches
- Show similarity scores with progress bars

---

## 3. Error Handling Workflow

### Common Error Scenarios

#### Invalid File Type
```
User uploads .txt file
    ↓
Frontend: Shows file type error
Backend: Returns 400 with message
    ↓
User sees: "Invalid file type. Allowed types: pdf, png, jpg, jpeg, tiff"
```

#### File Too Large
```
User uploads 15MB file
    ↓
Frontend: Shows size error
Backend: Returns 413 or 400
    ↓
User sees: "File size must be less than 10MB"
```

#### OCR Failure
```
Document uploaded
    ↓
OCR engine fails
    ↓
Backend: Catches exception, returns 500
    ↓
User sees: "Extraction failed. Please try a different image."
```

#### Invalid JSON in Verification
```
User submits malformed JSON
    ↓
Backend: JSON parse fails
    ↓
Returns 400: "Invalid JSON format for form_data"
```

---

## 4. Data Flow Diagrams

### Extraction Data Flow

```
┌─────────┐     ┌──────────┐     ┌─────────┐     ┌─────────┐
│  User   │────▶│ Frontend │────▶│ Backend │────▶│   OCR   │
└─────────┘     └──────────┘     └─────────┘     └─────────┘
                     │                 │               │
                     │                 │               │
                     │            [Process]       [Extract]
                     │                 │               │
                     │                 ▼               │
                     │            ┌─────────┐          │
                     │            │ Parser  │◀─────────┘
                     │            └─────────┘
                     │                 │
                     │            [Structure]
                     │                 │
                     │                 ▼
                     │            ┌─────────┐
                     │◀───────────│Response │
                     │            └─────────┘
                     │
                  [Display]
```

### Verification Data Flow

```
┌─────────┐     ┌──────────┐     ┌─────────┐     ┌─────────┐
│  User   │────▶│ Frontend │────▶│ Backend │────▶│   OCR   │
└─────────┘     └──────────┘     └─────────┘     └─────────┘
    │                                 │               │
    │                            [Extract]       [Process]
    │                                 │               │
    │                                 ▼               │
    │                            ┌─────────┐          │
    │                            │ Extract │◀─────────┘
    │                            │  Data   │
    │                            └─────────┘
    │                                 │
    └───────────────────────┐         │
                            │    [Compare]
                            │         │
                            ▼         ▼
                       ┌─────────────────┐
                       │  Verification   │
                       │    Service      │
                       └─────────────────┘
                                 │
                            [Calculate]
                                 │
                                 ▼
                       ┌─────────────────┐
                       │  Comparison     │
                       │    Report       │
                       └─────────────────┘
```

---

## 5. State Management

### Frontend States

#### Extraction Page States
- IDLE: No file uploaded
- FILE_SELECTED: File chosen, ready to process
- UPLOADING: File being sent to server
- PROCESSING: Backend processing document
- SUCCESS: Results received and displayed
- ERROR: Error occurred during process

#### Verification Page States
- IDLE: No file/data entered
- FILE_SELECTED: Document uploaded
- FORM_FILLED: Data entered
- VERIFYING: Comparison in progress
- SUCCESS: Results displayed
- ERROR: Error occurred

### Backend States

#### Request Lifecycle
1. REQUEST_RECEIVED
2. VALIDATING
3. PROCESSING
4. GENERATING_RESPONSE
5. COMPLETED or FAILED

---

## 6. Performance Considerations

### Optimization Strategies

#### Image Preprocessing
- Resize large images before OCR
- Apply optimal preprocessing pipeline
- Cache preprocessing results if needed

#### OCR Processing
- Use appropriate OCR language
- Adjust confidence thresholds
- Process multiple pages in parallel

#### API Response
- Stream large responses
- Compress response data
- Implement caching for repeated requests

---

## 7. Security Workflow

### File Upload Security
1. Validate file type and extension
2. Check file size limits
3. Scan for malicious content
4. Store in isolated directory
5. Delete after processing

### Data Security
- No persistent storage of documents
- Temporary files cleaned up
- No logging of personal data
- Secure file access permissions

---

## 8. Future Workflow Enhancements

### Batch Processing
- Multiple file uploads
- Queue-based processing
- Progress tracking
- Bulk results download

### Async Processing
- Long-running task handling
- Webhook notifications
- Status polling endpoint
- Background job queue

### Audit Trail
- Log all API requests
- Track extraction/verification history
- Generate usage reports
- Compliance logging

---

## Conclusion

This workflow ensures:
- Clear separation of concerns
- Robust error handling
- Efficient processing
- User-friendly experience
- Secure data handling