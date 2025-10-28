# 🎓 EdTech AI Platform - Quick Start Guide

## 🚀 How to Run Locally

### For macOS/Linux:
```bash
# Navigate to the project directory
cd /Users/rramanathan/Documents/Learning/API/Assignment/edtech-ai-platform

# Run the setup script
./setup.sh

# Start the server
python3 start_server.py
```

### For Windows:
```cmd
# Navigate to the project directory
cd C:\path\to\edtech-ai-platform

# Run the setup script
setup.bat

# Start the server
python start_server.py
```

### Manual Installation (if scripts fail):

1. **Install Dependencies:**
   ```bash
   pip3 install fastapi uvicorn jinja2 python-multipart
   ```

2. **Start the Server:**
   ```bash
   python3 start_server.py
   ```

## 📱 Access the Platform

After starting the server, open your web browser and navigate to:

- **Main Interface:** http://localhost:8001
- **API Documentation:** http://localhost:8001/docs
- **Metrics Dashboard:** http://localhost:8001/metrics
- **Health Check:** http://localhost:8001/health

## 🎯 What You Can Test

### 🔤 Natural Language Processing Services:
- **Content Generation:** Create educational content for different grade levels
- **Q&A System:** Ask questions and get intelligent answers
- **Text Summarization:** Summarize long educational texts
- **Assessment Generation:** Create quizzes and test questions

### 👁️ Computer Vision Services:
- **Document OCR:** Extract text from educational documents
- **Diagram Analysis:** Analyze mathematical diagrams and charts
- **Handwriting Recognition:** Convert handwritten text to digital format
- **Image Classification:** Classify educational images and materials

### 📊 LLMOps Monitoring:
- **Real-time Metrics:** Response times, accuracy scores, usage patterns
- **Performance Analytics:** Request throughput, error rates, system health
- **Interactive Dashboard:** Visual representation of all metrics

## 🛑 Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

## 🔧 Troubleshooting

### Port Issues:
- If port 8001 is busy, the server will automatically try the next available port
- Check the console output for the actual port being used

### Import Errors:
- Ensure all dependencies are installed: `pip3 install fastapi uvicorn jinja2 python-multipart`
- Try using `python` instead of `python3` on Windows

### Permission Issues:
- On macOS/Linux, make sure the setup script is executable: `chmod +x setup.sh`

### Browser Issues:
- Try refreshing the page if the interface doesn't load immediately
- Clear browser cache if experiencing display issues

## 🎓 Demo Features

The platform includes mock AI services that demonstrate functionality without requiring API keys:

- **Educational Content Generation:** Creates sample lesson plans and educational materials
- **Smart Q&A:** Provides intelligent responses to educational questions  
- **Document Analysis:** Simulates OCR and document processing capabilities
- **Real-time Metrics:** Shows comprehensive performance monitoring

## 🔄 Next Steps

1. **Add Real API Keys:** Configure `.env` file with actual OpenAI/Hugging Face API keys
2. **Customize Content:** Modify educational domains and grade levels
3. **Extend Features:** Add new AI capabilities specific to your use case
4. **Deploy to Production:** Set up proper authentication and security measures

Enjoy exploring the EdTech AI Platform! 🚀