"""
EdTech AI Learning Assistant Platform
Main FastAPI application entry point
"""

import os
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.requests import Request
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from loguru import logger

# Import our modules
from config.settings import settings
from app.api.nlp_endpoints import router as nlp_router
from app.api.cv_endpoints import router as cv_router
from monitoring.metrics import MetricsCollector


# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="An intelligent educational platform combining NLP and Computer Vision"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize templates and static files
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize metrics collector
metrics = MetricsCollector()

# Include API routers
app.include_router(nlp_router, prefix="/api/nlp", tags=["NLP"])
app.include_router(cv_router, prefix="/api/cv", tags=["Computer Vision"])


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with interactive demo interface."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": settings.app_version}


@app.get("/metrics")
async def get_metrics():
    """Get application metrics for monitoring."""
    if not settings.metrics_enabled:
        raise HTTPException(status_code=404, detail="Metrics disabled")
    
    return metrics.get_all_metrics()


@app.on_event("startup")
async def startup_event():
    """Application startup event."""
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    
    # Validate API keys
    if not settings.openai_api_key:
        logger.warning("OpenAI API key not configured")
    if not settings.huggingface_api_key:
        logger.warning("Hugging Face API key not configured")
    
    logger.info("Application startup complete")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown event."""
    logger.info("Shutting down application")


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )