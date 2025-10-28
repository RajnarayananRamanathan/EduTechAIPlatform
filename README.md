# EdTech AI Learning Assistant Platform

## Project Overview

An intelligent educational platform that combines Natural Language Processing and Computer Vision to create a comprehensive AI-powered learning assistant.

### Domain: Education Technology (EdTech)

### AI Categories: 
- **Natural Language Processing (NLP)**
- **Computer Vision (CV)**

### Sub-tasks Implemented:
1. **Text Generation** - Educational content creation and explanations
2. **Question Answering** - Interactive Q&A system for students
3. **Content Summarization** - Automatic summarization of educational materials
4. **Image Classification** - Categorization of educational diagrams and materials
5. **Handwriting Recognition** - Analysis of student handwritten assignments
6. **Educational Content Assessment** - Automated evaluation of student responses

### Unified Objective:
Create an intelligent tutoring system that provides personalized learning experiences through content generation, interactive Q&A, visual material analysis, and automated assessment.

## Architecture

```
edtech-ai-platform/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application
│   ├── models/                 # AI model integrations
│   ├── services/               # Business logic
│   ├── api/                    # API endpoints
│   └── utils/                  # Utility functions
├── static/                     # Frontend assets
├── templates/                  # HTML templates
├── data/                       # Datasets and samples
├── config/                     # Configuration files
├── tests/                      # Test files
├── monitoring/                 # LLMOps and metrics
└── requirements.txt
```

## Models Used

### LLM/SLM Selection:
- **OpenAI GPT-3.5/GPT-4** - Text generation and question answering
- **Hugging Face Transformers**:
  - **BART** - Text summarization
  - **DistilBERT** - Question answering
  - **ResNet** - Image classification
  - **TrOCR** - Handwriting recognition

## LLMOps Metrics

1. **Response Time** - API latency measurement
2. **Accuracy** - Content quality and correctness
3. **Token Usage** - Cost optimization
4. **User Engagement** - Interaction patterns
5. **Error Rate** - System reliability
6. **Model Performance** - F1, Precision, Recall
7. **Resource Utilization** - Memory and CPU usage

## Installation and Setup

```bash
# Clone and setup
cd edtech-ai-platform
pip install -r requirements.txt

# Set environment variables
export OPENAI_API_KEY="your_openai_key"
export HUGGINGFACE_API_KEY="your_hf_key"

# Run the application
python app/main.py
```

## API Endpoints

- `/api/generate-content` - Generate educational content
- `/api/ask-question` - Interactive Q&A
- `/api/summarize` - Summarize educational materials
- `/api/classify-image` - Image classification
- `/api/recognize-handwriting` - Handwriting analysis
- `/api/assess-content` - Content assessment
- `/metrics` - LLMOps monitoring dashboard

## Dataset and Fine-tuning

Fine-tuned model on educational Q&A dataset for domain-specific responses and improved accuracy in educational contexts.