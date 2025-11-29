# Installation Guide

Complete step-by-step guide to set up the OCR Text Extraction and Verification system.

## Prerequisites

### System Requirements
- Operating System: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- RAM: Minimum 4GB (8GB recommended)
- Disk Space: At least 2GB free

### Software Requirements
- Python 3.8 or higher
- Node.js 16.x or higher
- npm or yarn package manager
- Git (for cloning repository)

---

## Part 1: System Dependencies

### Install Tesseract OCR

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
sudo apt-get install libtesseract-dev
```

#### macOS
```bash
brew install tesseract
```

#### Windows
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer
3. Add Tesseract to PATH:
   - Right-click "This PC" > Properties > Advanced System Settings
   - Environment Variables > System Variables > Path > Edit
   - Add: `C:\Program Files\Tesseract-OCR`

#### Verify Installation
```bash
tesseract --version
```

---

## Part 2: Clone Repository

```bash
git clone https://github.com/your-team/ocr-extraction-verification.git
cd ocr-extraction-verification
```

---

## Part 3: Backend Setup

### Step 1: Navigate to Backend Directory
```bash
cd backend
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- FastAPI
- Uvicorn
- Tesseract OCR
- OpenCV
- Pillow
- And other dependencies

### Step 4: Configure Environment Variables

Create `.env` file in backend directory:

```bash
# Copy example file
cp .env.example .env

# Edit .env and update TESSERACT_CMD path if needed
```

On Windows, update `.env`:
```
TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
```

On Linux/macOS:
```
TESSERACT_CMD=/usr/bin/tesseract
```

### Step 5: Test Backend

```bash
# Start the server
python -m app.main

# Or using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Visit: http://localhost:8000/docs
You should see the Swagger API documentation.

---

## Part 4: Frontend Setup

### Step 1: Navigate to Frontend Directory
```bash
# Open a new terminal
cd frontend
```

### Step 2: Install Node Dependencies
```bash
npm install
```

This will install:
- React
- React Router
- Axios
- Tailwind CSS
- And other dependencies

### Step 3: Configure Environment

Create `.env` file in frontend directory:

```bash
VITE_API_URL=http://localhost:8000
```

### Step 4: Test Frontend

```bash
npm run dev
```

Visit: http://localhost:3000

You should see the application homepage.

---

## Part 5: Verification

### Test Complete System

1. Keep both backend and frontend running
2. Open browser: http://localhost:3000
3. Click "Start Extraction"
4. Upload a test document from `backend/sample_documents/`
5. Verify text extraction works
6. Test verification feature

---

## Part 6: Building for Production

### Backend Production

```bash
cd backend

# Install production dependencies only
pip install -r requirements.txt --no-dev

# Run with production settings
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend Production

```bash
cd frontend

# Build production bundle
npm run build

# The build will be in dist/ directory
# Serve using any static file server
```

Serve with simple HTTP server:
```bash
npm install -g serve
serve -s dist -p 3000
```

---

## Part 7: Docker Deployment (Optional)

### Build Docker Images

Backend:
```bash
cd backend
docker build -t ocr-backend .
docker run -p 8000:8000 ocr-backend
```

Frontend:
```bash
cd frontend
docker build -t ocr-frontend .
docker run -p 3000:3000 ocr-frontend
```

### Using Docker Compose

From project root:
```bash
docker-compose up -d
```

---

## Troubleshooting

### Common Issues

#### 1. Tesseract Not Found
**Error**: `pytesseract.pytesseract.TesseractNotFoundError`

**Solution**:
- Ensure Tesseract is installed
- Update `TESSERACT_CMD` in `.env` with correct path
- On Windows, check PATH environment variable

#### 2. Port Already in Use
**Error**: `Address already in use`

**Solution**:
```bash
# Find and kill process using port 8000
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/macOS
lsof -ti:8000 | xargs kill -9
```

#### 3. Module Not Found
**Error**: `ModuleNotFoundError: No module named 'X'`

**Solution**:
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt
```

#### 4. CORS Error
**Error**: `Access-Control-Allow-Origin`

**Solution**:
- Ensure backend is running on port 8000
- Check frontend `.env` has correct `VITE_API_URL`
- Verify CORS settings in `backend/app/main.py`

#### 5. File Upload Fails
**Error**: `413 Payload Too Large`

**Solution**:
- Check file size (must be < 10MB)
- Verify file format (PDF, JPG, PNG, TIFF only)

---

## System Requirements Check

Run this script to verify all requirements:

```bash
# Check Python version
python --version

# Check Node version
node --version

# Check npm version
npm --version

# Check Tesseract
tesseract --version

# Check pip packages
pip list | grep -E "fastapi|uvicorn|pytesseract"
```

---

## Next Steps

After successful installation:

1. Read the [API Documentation](../api/api_documentation.md)
2. Review [Architecture Documentation](../architecture/architecture_doc.md)
3. Check [Test Cases](../testing/test_cases.md)
4. Run the test suite

---

## Support

For installation issues:
1. Check troubleshooting section above
2. Review logs in terminal
3. Consult project documentation
4. Contact: [your-email@example.com]
