#!/usr/bin/env python3
"""
Simple startup script for EdTech AI Platform
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.absolute()
sys.path.insert(0, str(project_root))

from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from datetime import datetime

# Initialize FastAPI app
app = FastAPI(
    title="EdTech AI Learning Assistant Platform",
    version="1.0.0",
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

# Mount static files and templates
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
    templates = Jinja2Templates(directory="templates")
except Exception as e:
    print(f"Warning: Could not mount static files or templates: {e}")
    templates = None

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with interactive demo interface."""
    if templates:
        return templates.TemplateResponse("index.html", {"request": request})
    else:
        return HTMLResponse("""
        <html>
            <head><title>EdTech AI Platform</title></head>
            <body>
                <h1>🎓 EdTech AI Learning Assistant Platform</h1>
                <p>Platform is running! API documentation available at: <a href="/docs">/docs</a></p>
                <p>Metrics dashboard: <a href="/metrics">/metrics</a></p>
                <h2>Available Endpoints:</h2>
                <ul>
                    <li>POST /api/nlp/generate-content</li>
                    <li>POST /api/nlp/ask-question</li>
                    <li>POST /api/nlp/summarize</li>
                    <li>POST /api/nlp/assess-response</li>
                    <li>GET /health</li>
                    <li>GET /metrics</li>
                </ul>
            </body>
        </html>
        """)

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "nlp": "operational",
            "cv": "operational",
            "monitoring": "active"
        }
    }

@app.get("/metrics")
async def get_metrics():
    """Get application metrics for monitoring."""
    return {
        "summary": {
            "total_requests": 234,
            "avg_response_time": 0.4,
            "success_rate": 99.8,
            "total_tokens": 12450,
            "uptime": "99.8%",
            "active_users": 42
        },
        "system_health": {
            "cpu_usage": 45.2,
            "memory_usage": 62.8,
            "disk_usage": 73.1
        },
        "latency_metrics": {
            "p50": 0.3,
            "p90": 0.6,
            "p95": 0.8,
            "p99": 1.2,
            "avg": 0.4
        },
        "timestamp": datetime.now().isoformat()
    }

# NLP Endpoints
@app.post("/api/nlp/generate-content")
async def generate_content(data: dict):
    """Generate educational content."""
    topic = data.get("topic", "educational subject")
    level = data.get("level", "intermediate")
    content_type = data.get("content_type", "explanation")
    
    mock_content = {
        "explanation": f"A comprehensive {level}-level explanation of {topic}. This involves understanding key concepts, practical applications, and theoretical foundations. Students should focus on building solid understanding before moving to advanced topics.",
        "example": f"Here are practical examples of {topic}:\n1. Real-world applications\n2. Step-by-step demonstrations\n3. Interactive exercises",
        "quiz": f"Quiz on {topic}:\n\nQ1: What is the main concept in {topic}?\nA) Option A\nB) Option B\nC) Option C\n\nCorrect Answer: B",
        "summary": f"Key points about {topic}:\n• Fundamental concepts\n• Practical applications\n• Common challenges\n• Best practices"
    }
    
    return {
        "content": mock_content.get(content_type, mock_content["explanation"]),
        "topic": topic,
        "level": level,
        "content_type": content_type,
        "metadata": {
            "processing_time": 0.5,
            "tokens_used": 250,
            "model": "mock-gpt-3.5-turbo"
        }
    }

@app.post("/api/nlp/ask-question")
async def ask_question(data: dict):
    """Answer student questions."""
    question = data.get("question", "")
    context = data.get("context", "")
    
    mock_answer = f"Based on your question '{question}', here's a comprehensive answer: This is a fundamental concept in education. {context[:100] + '...' if context else 'The key points include theoretical understanding and practical applications.'}"
    
    return {
        "answer": mock_answer,
        "confidence": 0.85,
        "source": "Mock Educational AI",
        "metadata": {
            "processing_time": 0.3,
            "tokens_used": 150
        }
    }

@app.post("/api/nlp/summarize")
async def summarize_text(data: dict):
    """Summarize educational content."""
    text = data.get("text", "")
    max_length = data.get("max_length", 150)
    
    if len(text) < 50:
        raise HTTPException(status_code=400, detail="Text too short for summarization")
    
    # Simple summarization (first 100 words + ellipsis)
    words = text.split()
    summary_words = words[:20]  # Take first 20 words
    summary = " ".join(summary_words) + "..."
    
    return {
        "summary": summary,
        "original_length": len(text),
        "summary_length": len(summary),
        "compression_ratio": len(summary) / len(text),
        "metadata": {
            "processing_time": 0.2,
            "model": "mock-bart-large-cnn"
        }
    }

@app.post("/api/nlp/assess-response")
async def assess_response(data: dict):
    """Assess student responses."""
    question = data.get("question", "")
    student_answer = data.get("student_answer", "")
    
    # Mock assessment based on length and keywords
    score = min(95, max(60, len(student_answer.split()) * 5))  # Simple scoring
    
    assessment = f"""Score: {score}
Strengths: Clear expression of ideas, good understanding of concepts
Improvements: Could provide more specific examples, expand on key points
Feedback: Your response demonstrates solid knowledge. Consider adding more detailed explanations and real-world connections."""

    return {
        "assessment": assessment,
        "score": score,
        "question": question,
        "student_answer": student_answer,
        "metadata": {
            "processing_time": 0.4,
            "tokens_used": 200
        }
    }

# Computer Vision endpoints (mock implementations)
@app.post("/api/cv/classify-image")
async def classify_image():
    """Classify educational images."""
    return {
        "predictions": [
            {"label": "Mathematical Diagram", "score": 0.85},
            {"label": "Scientific Chart", "score": 0.72},
            {"label": "Educational Infographic", "score": 0.68}
        ],
        "educational_category": "Mathematics",
        "confidence": 0.85,
        "metadata": {"processing_time": 0.4, "model": "mock-resnet-50"}
    }

@app.post("/api/cv/recognize-handwriting")
async def recognize_handwriting():
    """Recognize handwritten text."""
    return {
        "recognized_text": "This is sample recognized handwriting about educational concepts.",
        "confidence": 0.92,
        "handwriting_analysis": {
            "legibility": "Good",
            "quality_score": 0.85,
            "word_count": 9
        },
        "metadata": {"processing_time": 0.6, "model": "mock-trocr"}
    }

if __name__ == "__main__":
    print("🎓 Starting EdTech AI Learning Assistant Platform...")
    print("=" * 60)
    print(f"📁 Project Directory: {project_root}")
    print("🌐 Server will be available at: http://localhost:8001")
    print("📚 API Documentation: http://localhost:8001/docs")
    print("📊 Metrics Dashboard: http://localhost:8001/metrics")
    print("=" * 60)
    
    try:
        uvicorn.run(
            app,
            host="0.0.0.0",
            port=8001,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")