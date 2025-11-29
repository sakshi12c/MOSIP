"""
FastAPI Main Application Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.api import extraction, verification
from app.config import settings

app = FastAPI(
    title="OCR Text Extraction and Verification API",
    description="API for extracting text from documents and verifying data accuracy",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads directory if it doesn't exist
os.makedirs("uploads", exist_ok=True)

# Include API routers
app.include_router(extraction.router, prefix="/api", tags=["Extraction"])
app.include_router(verification.router, prefix="/api", tags=["Verification"])

@app.get("/")
async def root():
    return {
        "message": "OCR Text Extraction and Verification API",
        "version": "1.0.0",
        "endpoints": {
            "extraction": "/api/extract",
            "verification": "/api/verify",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)