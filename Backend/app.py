# app.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path

from routes.document import (
    router as document_router
)

from routes.report import (
    router as report_router
)

app = FastAPI(
    title="Policy OCR API",
    description="Insurance Policy Data Extraction using Gemini",
    version="1.0.0"
)


# Create uploads directory automatically
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health Check
@app.get("/")
async def root():
    return {
        "status": "running",
        "message": "Policy OCR API is working"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }


# Register Routes
app.include_router(
    document_router,
    prefix="/api/document",
    tags=["Document Extraction"]
)


app.include_router(
    report_router,
    prefix="/api/report",
    tags=["Report"]
)