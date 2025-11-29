# Test Scenarios

Comprehensive test scenarios for the OCR Text Extraction and Verification system.

---

## Scenario 1: Perfect ID Card Extraction

**Objective**: Test extraction from a high-quality ID card

**Test Data**:
- File: `id_card_sample.jpg`
- Quality: High resolution, clear text, good lighting

**Steps**:
1. Navigate to extraction page
2. Upload `id_card_sample.jpg`
3. Click "Extract Text"
4. Wait for processing

**Expected Results**:
- Status: Success (200)
- Confidence Score: > 85%
- Extracted Fields:
  - name: "John Doe"
  - id_number: "123456"
  - date_of_birth: "01/01/1990"
  - email: "john.doe@example.com"
- Processing Time: < 5 seconds

---

## Scenario 2: Multi-Page PDF Form Extraction

**Objective**: Test extraction from multi-page document

**Test Data**:
- File: `form_multi_page.pdf` (2-3 pages)
- Contains: Application form with multiple sections

**Steps**:
1. Upload multi-page PDF
2. Extract text
3. Verify all pages processed

**Expected Results**:
- All pages text combined
- Fields from all pages extracted
- Confidence score calculated across pages
- Processing Time: < 10 seconds

---

## Scenario 3: Poor Quality Document Handling

**Objective**: Test system with low-quality scan

**Test Data**:
- File: `id_card_poor_quality.jpg`
- Issues: Low resolution, blurry, poor lighting

**Steps**:
1. Upload poor quality image
2. Attempt extraction

**Expected Results**:
- Status: Success (does not crash)
- Confidence Score: 30-60%
- Some fields may be missing or incorrect
- System provides warning about low confidence
- Suggestion to upload better quality image

---

## Scenario 4: Exact Match Verification

**Objective**: Verify data that exactly matches document

**Test Data**:
- File: `id_card_sample.jpg`
- Form Data:
  ```json
  {
    "name": "John Doe",
    "id_number": "123456",
    "date_of_birth": "01/01/1990"
  }
  ```

**Steps**:
1. Upload document
2. Enter exact matching data
3. Click "Verify Data"

**Expected Results**:
- is_verified: true
- overall_match_score: >= 0.95
- All fields show "MATCH" status
- Mismatches array is empty
- Green success indicator displayed

---

## Scenario 5: Partial Match Detection

**Objective**: Detect minor typos in submitted data

**Test Data**:
- File: `id_card_sample.jpg`
- Form Data:
  ```json
  {
    "name": "John Do",
    "id_number": "123456",
    "date_of_birth": "01/01/1990"
  }
  ```

**Steps**:
1. Upload document
2. Enter data with minor typo ("Do" instead of "Doe")
3. Verify

**Expected Results**:
- is_verified: false (below 85% threshold)
- overall_match_score: 0.75-0.85
- "name" field shows similarity ~90%
- Other fields show 100% match
- Mismatch highlighted for "name"

---

## Scenario 6: Complete Mismatch

**Objective**: Detect completely wrong data

**Test Data**:
- File: `id_card_sample.jpg`
- Form Data:
  ```json
  {
    "name": "Jane Smith",
    "id_number": "999999",
    "date_of_birth": "15/06/1985"
  }
  ```

**Steps**:
1. Upload document
2. Enter completely different data
3. Verify

**Expected Results**:
- is_verified: false
- overall_match_score: < 0.50
- All fields show "MISMATCH"
- All fields in mismatches array
- Red error indicator
- Clear message: "Verification failed. 3 out of 3 fields did not match."

---

## Scenario 7: Invalid File Type Upload

**Objective**: Test error handling for unsupported files

**Test Data**:
- File: `document.txt` (text file)

**Steps**:
1. Try to upload .txt file
2. Attempt extraction

**Expected Results**:
- Frontend: File rejected before upload
- Backend (if bypassed): 400 error
- Error Message: "Invalid file type. Allowed types: pdf, png, jpg, jpeg, tiff"
- User can try again with valid file

---

## Scenario 8: File Size Limit

**Objective**: Test handling of oversized files

**Test Data**:
- File: `large_document.pdf` (> 10MB)

**Steps**:
1. Try to upload large file
2. Attempt extraction

**Expected Results**:
- Frontend: Warning before upload
- Backend: 413 or 400 error
- Error Message: "File size must be less than 10MB"
- Suggestion to compress or resize image

---

## Scenario 9: Empty/Blank Document

**Objective**: Handle document with no text

**Test Data**:
- File: `blank_page.pdf` (empty page)

**Steps**:
1. Upload blank document
2. Extract text

**Expected Results**:
- Status: Success (no crash)
- extracted_text: "" (empty)
- structured_fields: {} (empty)
- confidence_score: 0 or very low
- Message: "No text detected in document"

---

## Scenario 10: Special Characters Handling

**Objective**: Test extraction of special characters

**Test Data**:
- File: Document with special chars: @, #, $, %, &, ñ, é, ü

**Steps**:
1. Upload document with special characters
2. Extract text

**Expected Results**:
- Special characters extracted correctly
- No encoding errors
- Email addresses with @ symbol work
- Accented characters preserved (if supported)

---

## Scenario 11: Certificate Verification Workflow

**Objective**: Complete workflow for certificate verification

**Test Data**:
- File: `certificate_sample.png`

**Steps**:
1. Extract text from certificate
2. Get certificate ID: "CERT-2023-12345"
3. Verify against database entry

**Expected Results**:
- Name extracted: "Robert Johnson"
- Certificate ID: "CERT-2023-12345"
- Date: "10/12/2023"
- Course name extracted correctly

---

## Scenario 12: Case Sensitivity

**Objective**: Verify case-insensitive comparison

**Test Data**:
- Extracted: "JOHN DOE"
- Submitted: "john doe"

**Steps**:
1. Upload document with uppercase text
2. Enter lowercase data
3. Verify

**Expected Results**:
- Should MATCH (case-insensitive)
- Similarity score: >= 0.95
- is_verified: true

---

## Scenario 13: Whitespace Handling

**Objective**: Handle extra whitespace

**Test Data**:
- Extracted: "John  Doe" (double space)
- Submitted: "John Doe" (single space)

**Steps**:
1. Upload document
2. Enter data with different spacing
3. Verify

**Expected Results**:
- Should MATCH (whitespace normalized)
- Similarity score: >= 0.95
- Whitespace differences ignored

---

## Scenario 14: Date Format Variations

**Objective**: Handle different date formats

**Test Data**:
- Extracted: "01/01/1990"
- Submitted variations:
  - "01-01-1990"
  - "1/1/1990"
  - "01.01.1990"

**Steps**:
1. Test each date format
2. Verify matching

**Expected Results**:
- All formats should have high similarity (> 0.80)
- System recognizes date variations
- Suggests standardization

---

## Scenario 15: Concurrent Requests

**Objective**: Test system under load

**Test Data**:
- 10 simultaneous upload requests

**Steps**:
1. Send 10 extraction requests at once
2. Monitor responses

**Expected Results**:
- All requests processed successfully
- No timeouts
- Response times remain reasonable
- No data mixing between requests
- Each request gets correct UUID

---

## Scenario 16: API Rate Limiting (if implemented)

**Objective**: Test rate limiting behavior

**Steps**:
1. Send 100 requests in rapid succession
2. Monitor responses

**Expected Results**:
- Rate limit triggered after threshold
- 429 status code returned
- Clear error message
- Retry-After header provided

---

## Scenario 17: Cross-Browser Testing

**Objective**: Ensure compatibility

**Test Browsers**:
- Chrome
- Firefox
- Safari
- Edge

**Steps**:
1. Test extraction in each browser
2. Test verification in each browser
3. Check file upload works

**Expected Results**:
- Consistent behavior across browsers
- No JavaScript errors
- File upload works in all
- UI displays correctly

---

## Scenario 18: Mobile Responsiveness

**Objective**: Test on mobile devices

**Test Devices**:
- iPhone (Safari)
- Android (Chrome)
- Tablet

**Steps**:
1. Access application on mobile
2. Upload photo from camera
3. Test extraction and verification

**Expected Results**:
- UI adapts to mobile screen
- Camera upload works
- Touch interactions smooth
- Results readable on small screen

---

## Scenario 19: Network Failure Recovery

**Objective**: Handle network interruptions

**Steps**:
1. Start file upload
2. Disconnect network mid-upload
3. Reconnect network

**Expected Results**:
- Clear error message displayed
- Upload can be retried
- No partial data corruption
- User informed of network issue

---

## Scenario 20: Session Timeout

**Objective**: Handle long idle periods

**Steps**:
1. Upload file
2. Wait 30 minutes idle
3. Try to extract

**Expected Results**:
- Request still works (stateless API)
- Or session timeout message if auth used
- User can continue after re-auth

---

## Scenario 21: Progressive Enhancement

**Objective**: Test without JavaScript

**Steps**:
1. Disable JavaScript in browser
2. Access application

**Expected Results**:
- Basic functionality available
- Or clear message that JS required
- Graceful degradation

---

## Scenario 22: Accessibility Testing

**Objective**: Ensure accessible to all users

**Steps**:
1. Test with screen reader
2. Test keyboard navigation only
3. Check color contrast

**Expected Results**:
- All elements have proper ARIA labels
- Can navigate entire app with keyboard
- Color contrast meets WCAG standards
- Form fields properly labeled

---

## Scenario 23: Memory Leak Test

**Objective**: Ensure no memory leaks

**Steps**:
1. Upload 100 files sequentially
2. Monitor memory usage

**Expected Results**:
- Memory usage remains stable
- Temporary files cleaned up
- No memory leaks in browser
- Backend memory stable

---

## Scenario 24: Database Stress Test (if applicable)

**Objective**: Test database performance

**Steps**:
1. Store 10,000 extraction results
2. Query and retrieve
3. Monitor performance

**Expected Results**:
- Query times remain fast
- Indexes work properly
- No deadlocks
- Backup/restore works

---

## Scenario 25: End-to-End User Journey

**Objective**: Complete realistic user workflow

**Steps**:
1. User receives ID card scan
2. Uploads to extraction page
3. Reviews extracted data
4. Corrects one field
5. Re-uploads for verification
6. Gets verification report
7. Downloads results

**Expected Results**:
- Smooth workflow
- No confusion at any step
- Clear feedback at each stage
- Final results downloadable
- User satisfaction

---

## Test Execution Matrix

| Scenario | Priority | Status | Pass/Fail | Notes |
|----------|----------|--------|-----------|-------|
| S1 | High | Pending | - | - |
| S2 | High | Pending | - | - |
| S3 | Medium | Pending | - | - |
| S4 | High | Pending | - | - |
| S5 | High | Pending | - | - |
| ... | ... | ... | ... | ... |

---

## Automated Test Suite

```bash
# Run all scenarios
pytest tests/ -v --scenarios

# Run specific scenario
pytest tests/ -v -k "scenario_1"

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

---

## Conclusion

These scenarios cover:
- Happy path testing
- Error handling
- Edge cases
- Performance testing
- Security testing
- Usability testing
- Accessibility testing

Execute all scenarios before production deployment.