# 🚀 Local Setup & Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for cloning)

## Quick Start (5 minutes)

### Step 1: Navigate to Project Directory
```bash
cd /Users/rramanathan/Documents/Learning/API/Assignment/edtech-ai-platform
```

### Step 2: Install Dependencies
```bash
# Install required Python packages
pip install -r requirements.txt

# Or if you prefer using pip3
pip3 install -r requirements.txt
```

### Step 3: Set Up Environment (Optional)
```bash
# Copy environment template
cp .env.example .env

# Edit .env file to add your API keys (optional for demo)
# OPENAI_API_KEY=your_key_here
# HUGGINGFACE_API_KEY=your_key_here
```

### Step 4: Run the Application
```bash
# Start the web server
python3 app/main.py

# The server will start on: http://localhost:8000
```

### Step 5: Access the Application
Open your web browser and go to:
- **Main Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Metrics Dashboard**: http://localhost:8000/metrics

## Alternative Installation Methods

### Option 1: Using Virtual Environment (Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python app/main.py
```

### Option 2: Using Conda
```bash
# Create conda environment
conda create -n edtech-ai python=3.9

# Activate environment
conda activate edtech-ai

# Install dependencies
pip install -r requirements.txt

# Run application
python app/main.py
```

## Testing the Installation

### 1. Run Demo Script
```bash
# Test the project setup
python3 demo.py
```

### 2. Test API Endpoints
```bash
# Test with curl
curl http://localhost:8000/health
curl http://localhost:8000/metrics
```

### 3. Interactive Web Interface
1. Open browser to http://localhost:8000
2. Try the NLP services (text generation, Q&A)
3. Upload images for Computer Vision analysis
4. Check the metrics dashboard

## Troubleshooting

### Common Issues:

#### 1. Port Already in Use
```bash
# If port 8000 is busy, use a different port
python3 app/main.py --port 8001
```

#### 2. Missing Dependencies
```bash
# Install individual packages if needed
pip install fastapi uvicorn jinja2 python-multipart
```

#### 3. Permission Issues
```bash
# Use user install if needed
pip install --user -r requirements.txt
```

#### 4. Python Command Not Found
```bash
# Try different Python commands
python3 app/main.py
# or
python app/main.py
# or
py app/main.py  # On Windows
```

## Configuration Options

### Environment Variables (.env file)
```bash
# API Keys (optional for demo)
OPENAI_API_KEY=your_openai_key
HUGGINGFACE_API_KEY=your_hf_key

# Server Settings
DEBUG=True
HOST=0.0.0.0
PORT=8000

# Model Settings
OPENAI_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.7
```

### Command Line Options
```bash
# Custom host and port
python3 app/main.py --host 127.0.0.1 --port 8080

# Debug mode
python3 app/main.py --reload
```

## Development Mode

### For Development with Auto-Reload:
```bash
# Install uvicorn directly
pip install uvicorn[standard]

# Run with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### For Production Deployment:
```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## Features Available Locally

### ✅ What Works Without API Keys:
- Interactive web interface
- Mock AI responses for all services
- Metrics collection and monitoring
- File upload and processing simulation
- Complete API endpoint testing
- Documentation and examples

### 🔑 What Requires API Keys:
- Real OpenAI GPT responses
- Actual Hugging Face model integration
- Production-quality AI processing

## Next Steps After Setup

1. **Explore the Web Interface**
   - Try different NLP tasks
   - Upload sample images
   - Check the metrics dashboard

2. **Test API Endpoints**
   - Use the built-in API docs at `/docs`
   - Try the example scripts in `examples/`
   - Test with Postman or curl

3. **Customize for Your Needs**
   - Add your own API keys for real AI processing
   - Modify the educational content domains
   - Extend with additional AI capabilities

4. **Deploy to Production**
   - Set up proper environment variables
   - Configure a production web server
   - Add authentication and security measures

## Support

If you encounter any issues:
1. Check the console output for error messages
2. Verify all dependencies are installed correctly
3. Make sure Python 3.8+ is being used
4. Check that the port 8000 is available

The application includes comprehensive error handling and should provide helpful error messages if something goes wrong.