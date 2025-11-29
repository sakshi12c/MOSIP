# Integration Guide

Complete guide for integrating the OCR Text Extraction and Verification API into your application.

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [API Integration](#api-integration)
3. [Frontend Integration](#frontend-integration)
4. [Backend Integration](#backend-integration)
5. [MOSIP Integration](#mosip-integration)
6. [Error Handling](#error-handling)
7. [Best Practices](#best-practices)

---

## Getting Started

### Prerequisites

- API running at base URL (default: http://localhost:8000)
- API key (if authentication implemented)
- Understanding of multipart/form-data requests

### Quick Start

```bash
# Test if API is running
curl http://localhost:8000/health
```

---

## API Integration

### 1. Text Extraction Integration

#### Basic Integration (JavaScript)

```javascript
async function extractText(file) {
  const formData = new FormData();
  formData.append('file', file);

  try {
    const response = await fetch('http://localhost:8000/api/extract', {
      method: 'POST',
      body: formData
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Extraction failed:', error);
    throw error;
  }
}

// Usage
const fileInput = document.getElementById('fileInput');
const file = fileInput.files[0];
const result = await extractText(file);
console.log('Extracted text:', result.extracted_text);
console.log('Structured fields:', result.structured_fields);
```

#### Python Integration

```python
import requests

def extract_text(file_path):
    url = 'http://localhost:8000/api/extract'
    
    with open(file_path, 'rb') as f:
        files = {'file': f}
        response = requests.post(url, files=files)
    
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Extraction failed: {response.text}")

# Usage
result = extract_text('document.pdf')
print(f"Confidence: {result['confidence_score']}%")
print(f"Fields: {result['structured_fields']}")
```

#### cURL Example

```bash
curl -X POST http://localhost:8000/api/extract \
  -F "file=@/path/to/document.pdf" \
  -H "Content-Type: multipart/form-data"
```

---

### 2. Data Verification Integration

#### JavaScript Integration

```javascript
async function verifyData(file, formData) {
  const data = new FormData();
  data.append('file', file);
  data.append('form_data', JSON.stringify(formData));

  try {
    const response = await fetch('http://localhost:8000/api/verify', {
      method: 'POST',
      body: data
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const result = await response.json();
    return result;
  } catch (error) {
    console.error('Verification failed:', error);
    throw error;
  }
}

// Usage
const file = fileInput.files[0];
const formData = {
  name: 'John Doe',
  id_number: '123456',
  date_of_birth: '01/01/1990'
};

const result = await verifyData(file, formData);
console.log('Verification passed:', result.is_verified);
console.log('Match score:', result.overall_match_score);
console.log('Mismatches:', result.mismatches);
```

#### Python Integration

```python
import requests
import json

def verify_data(file_path, form_data):
    url = 'http://localhost:8000/api/verify'
    
    with open(file_path, 'rb') as f:
        files = {'file': f}
        data = {'form_data': json.dumps(form_data)}
        response = requests.post(url, files=files, data=data)
    
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Verification failed: {response.text}")

# Usage
form_data = {
    'name': 'John Doe',
    'id_number': '123456'
}
result = verify_data('id_card.jpg', form_data)
print(f"Verified: {result['is_verified']}")
```

---

## Frontend Integration

### React Integration

#### 1. Install Dependencies

```bash
npm install axios
```

#### 2. Create API Service

```javascript
// src/services/ocrApi.js
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

export const ocrApi = {
  async extract(file) {
    const formData = new FormData();
    formData.append('file', file);

    const response = await axios.post(`${API_BASE_URL}/api/extract`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });

    return response.data;
  },

  async verify(file, data) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('form_data', JSON.stringify(data));

    const response = await axios.post(`${API_BASE_URL}/api/verify`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });

    return response.data;
  }
};
```

#### 3. Use in Component

```javascript
import React, { useState } from 'react';
import { ocrApi } from './services/ocrApi';

function ExtractionComponent() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleFileUpload = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    setLoading(true);
    try {
      const data = await ocrApi.extract(file);
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
      alert('Extraction failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <input type="file" onChange={handleFileUpload} />
      {loading && <p>Processing...</p>}
      {result && (
        <div>
          <h3>Confidence: {result.confidence_score}%</h3>
          <pre>{JSON.stringify(result.structured_fields, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default ExtractionComponent;
```

### Vue.js Integration

```javascript
// Vue 3 Composition API
import { ref } from 'vue';
import axios from 'axios';

export default {
  setup() {
    const result = ref(null);
    const loading = ref(false);

    const extractText = async (file) => {
      loading.value = true;
      const formData = new FormData();
      formData.append('file', file);

      try {
        const response = await axios.post(
          'http://localhost:8000/api/extract',
          formData
        );
        result.value = response.data;
      } catch (error) {
        console.error('Error:', error);
      } finally {
        loading.value = false;
      }
    };

    return { result, loading, extractText };
  }
};
```

---

## Backend Integration

### Express.js Integration

```javascript
const express = require('express');
const multer = require('multer');
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

const app = express();
const upload = multer({ dest: 'uploads/' });

app.post('/extract', upload.single('file'), async (req, res) => {
  try {
    const formData = new FormData();
    formData.append('file', fs.createReadStream(req.file.path));

    const response = await axios.post(
      'http://localhost:8000/api/extract',
      formData,
      {
        headers: formData.getHeaders()
      }
    );

    // Clean up uploaded file
    fs.unlinkSync(req.file.path);

    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.listen(3000);
```

### Django Integration

```python
# views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import requests

@csrf_exempt
def extract_text(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        if not file:
            return JsonResponse({'error': 'No file provided'}, status=400)
        
        files = {'file': file}
        response = requests.post(
            'http://localhost:8000/api/extract',
            files=files
        )
        
        return JsonResponse(response.json())
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)
```

---

## MOSIP Integration

### Pre-registration Integration

```python
# Integrate OCR with MOSIP Pre-registration
import requests

class MOSIPOCRIntegration:
    def __init__(self, ocr_api_url, mosip_api_url):
        self.ocr_api_url = ocr_api_url
        self.mosip_api_url = mosip_api_url
    
    def extract_and_populate(self, document_file, pre_reg_id):
        # Step 1: Extract text from document
        ocr_result = self.extract_text(document_file)
        
        # Step 2: Map OCR fields to MOSIP fields
        mosip_data = self.map_to_mosip_format(ocr_result['structured_fields'])
        
        # Step 3: Update MOSIP pre-registration
        self.update_pre_registration(pre_reg_id, mosip_data)
        
        return mosip_data
    
    def extract_text(self, document_file):
        with open(document_file, 'rb') as f:
            files = {'file': f}
            response = requests.post(
                f"{self.ocr_api_url}/api/extract",
                files=files
            )
        return response.json()
    
    def map_to_mosip_format(self, ocr_fields):
        # Map OCR extracted fields to MOSIP format
        return {
            'fullName': ocr_fields.get('name', ''),
            'dateOfBirth': ocr_fields.get('date_of_birth', ''),
            'emailID': ocr_fields.get('email', ''),
            'phone': ocr_fields.get('phone', ''),
            'addressLine1': ocr_fields.get('address', '')
        }
    
    def update_pre_registration(self, pre_reg_id, data):
        # Update MOSIP pre-registration with extracted data
        response = requests.put(
            f"{self.mosip_api_url}/pre-registration/v1/applications/{pre_reg_id}",
            json=data
        )
        return response.json()
```

### Registration Client Integration

```python
# Integration with MOSIP Registration Client
def integrate_with_registration(document_path):
    # Extract text
    ocr_result = extract_text(document_path)
    
    # Verify against entered data
    entered_data = get_entered_registration_data()
    verification = verify_data(document_path, entered_data)
    
    if verification['is_verified']:
        # Proceed with registration
        complete_registration(ocr_result, verification)
    else:
        # Flag for manual review
        flag_for_review(verification['mismatches'])
```

---

## Error Handling

### Client-Side Error Handling

```javascript
async function robustExtraction(file) {
  try {
    const result = await extractText(file);
    return { success: true, data: result };
  } catch (error) {
    if (error.response) {
      // Server responded with error
      switch (error.response.status) {
        case 400:
          return { 
            success: false, 
            error: 'Invalid file. Please check file type and size.' 
          };
        case 413:
          return { 
            success: false, 
            error: 'File too large. Maximum size is 10MB.' 
          };
        case 500:
          return { 
            success: false, 
            error: 'Server error. Please try again.' 
          };
        default:
          return { 
            success: false, 
            error: 'Unknown error occurred.' 
          };
      }
    } else if (error.request) {
      // Request made but no response
      return { 
        success: false, 
        error: 'No response from server. Check your connection.' 
      };
    } else {
      // Error in request setup
      return { 
        success: false, 
        error: error.message 
      };
    }
  }
}
```

### Retry Logic

```javascript
async function extractWithRetry(file, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await extractText(file);
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      await new Promise(resolve => setTimeout(resolve, 1000 * (i + 1)));
    }
  }
}
```

---

## Best Practices

### 1. File Validation

```javascript
function validateFile(file) {
  const allowedTypes = ['application/pdf', 'image/jpeg', 'image/png', 'image/tiff'];
  const maxSize = 10 * 1024 * 1024; // 10MB

  if (!allowedTypes.includes(file.type)) {
    throw new Error('Invalid file type');
  }

  if (file.size > maxSize) {
    throw new Error('File too large');
  }

  return true;
}
```

### 2. Progress Indication

```javascript
async function extractWithProgress(file, onProgress) {
  const formData = new FormData();
  formData.append('file', file);

  return axios.post('http://localhost:8000/api/extract', formData, {
    onUploadProgress: (progressEvent) => {
      const percentCompleted = Math.round(
        (progressEvent.loaded * 100) / progressEvent.total
      );
      onProgress(percentCompleted);
    }
  });
}
```

### 3. Result Caching

```javascript
const cache = new Map();

async function cachedExtraction(file) {
  const fileHash = await getFileHash(file);
  
  if (cache.has(fileHash)) {
    return cache.get(fileHash);
  }

  const result = await extractText(file);
  cache.set(fileHash, result);
  return result;
}
```

### 4. Batch Processing

```javascript
async function batchExtract(files) {
  const promises = files.map(file => extractText(file));
  return Promise.allSettled(promises);
}
```

---

## Testing Integration

### Unit Tests

```javascript
describe('OCR API Integration', () => {
  it('should extract text from valid file', async () => {
    const file = new File(['content'], 'test.pdf', { type: 'application/pdf' });
    const result = await extractText(file);
    
    expect(result).toHaveProperty('extracted_text');
    expect(result).toHaveProperty('confidence_score');
  });

  it('should reject invalid file type', async () => {
    const file = new File(['content'], 'test.txt', { type: 'text/plain' });
    
    await expect(extractText(file)).rejects.toThrow();
  });
});
```

---

## Support and Resources

- API Documentation: http://localhost:8000/docs
- Postman Collection: Available in `/documentation/api/`
- Example Code: Check `/examples/` directory
- Issues: Report on GitHub

---

## Conclusion

This guide covers basic to advanced integration scenarios. For specific use cases not covered here, refer to the API documentation or contact support.