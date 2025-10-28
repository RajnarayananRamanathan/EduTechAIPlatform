# 🧪 EdTech AI Platform - Testing Guide

## 🎯 How to Test with Custom Inputs

### Method 1: Web Interface Testing (Recommended)

1. **Start the server** (if not already running):
   ```bash
   cd /Users/rramanathan/Documents/Learning/API/Assignment/edtech-ai-platform
   python3 start_server.py
   ```

2. **Open your browser** and go to: http://localhost:8001

3. **Test each service with your custom inputs:**

#### 🔤 Natural Language Processing Tests:

**Content Generation:**
- Grade Level: Select from K-12
- Subject: Math, Science, English, History, etc.
- Topic: Enter your custom topic (e.g., "Photosynthesis", "Algebra", "World War II")
- Content Type: Lesson Plan, Quiz, Summary, etc.

**Q&A System:**
- Enter any educational question:
  - "Explain the water cycle for 5th graders"
  - "What is the Pythagorean theorem?"
  - "How does photosynthesis work?"

**Text Summarization:**
- Paste any educational text you want summarized
- Choose summary length: Brief, Detailed, or Key Points

**Assessment Generation:**
- Topic: Your custom subject area
- Difficulty: Beginner, Intermediate, Advanced
- Question Type: Multiple Choice, Short Answer, Essay

#### 👁️ Computer Vision Tests:

**Document OCR:**
- Upload images of: textbooks, handwritten notes, worksheets
- Supported formats: JPG, PNG, PDF

**Diagram Analysis:**
- Upload: math diagrams, science charts, flowcharts
- Get automated analysis and explanations

**Handwriting Recognition:**
- Upload photos of handwritten assignments
- Convert to digital text

### Method 2: API Testing with Custom Scripts

Create custom test scripts to interact with the API directly:

#### Example: Custom NLP Test
```python
import requests
import json

# Test Content Generation
def test_content_generation(topic, grade, subject):
    url = "http://localhost:8001/api/nlp/generate-content"
    data = {
        "topic": topic,
        "grade_level": grade,
        "subject": subject,
        "content_type": "lesson_plan"
    }
    
    response = requests.post(url, json=data)
    print(f"Response: {response.json()}")

# Test with your custom inputs
test_content_generation("Solar System", "6", "Science")
test_content_generation("Fractions", "4", "Math")
```

#### Example: Custom Q&A Test
```python
def test_qa_system(question, context=""):
    url = "http://localhost:8001/api/nlp/qa"
    data = {
        "question": question,
        "context": context
    }
    
    response = requests.post(url, json=data)
    print(f"Q: {question}")
    print(f"A: {response.json()['answer']}")

# Test with your questions
test_qa_system("What is photosynthesis?")
test_qa_system("How do you solve quadratic equations?")
```

### Method 3: cURL Testing (Command Line)

Test APIs directly from terminal:

```bash
# Test Content Generation
curl -X POST "http://localhost:8001/api/nlp/generate-content" \
     -H "Content-Type: application/json" \
     -d '{
       "topic": "Ancient Egypt",
       "grade_level": "7",
       "subject": "History",
       "content_type": "lesson_plan"
     }'

# Test Q&A System
curl -X POST "http://localhost:8001/api/nlp/qa" \
     -H "Content-Type: application/json" \
     -d '{
       "question": "What is the capital of France?",
       "context": "Geography lesson about European capitals"
     }'

# Test Text Summarization
curl -X POST "http://localhost:8001/api/nlp/summarize" \
     -H "Content-Type: application/json" \
     -d '{
       "text": "Your long educational text here...",
       "max_length": 100
     }'
```

### Method 4: Interactive Python Testing

Create an interactive test session:

```python
# test_interactive.py
import requests
import json

BASE_URL = "http://localhost:8001"

def interactive_content_test():
    print("🎓 EdTech AI - Interactive Content Generation Test")
    
    topic = input("Enter topic: ")
    grade = input("Enter grade level (K-12): ")
    subject = input("Enter subject: ")
    content_type = input("Enter content type (lesson_plan/quiz/summary): ")
    
    response = requests.post(f"{BASE_URL}/api/nlp/generate-content", json={
        "topic": topic,
        "grade_level": grade,
        "subject": subject,
        "content_type": content_type
    })
    
    print("\n📄 Generated Content:")
    print(response.json())

def interactive_qa_test():
    print("🤔 EdTech AI - Interactive Q&A Test")
    
    while True:
        question = input("\nEnter your question (or 'quit' to exit): ")
        if question.lower() == 'quit':
            break
            
        response = requests.post(f"{BASE_URL}/api/nlp/qa", json={
            "question": question,
            "context": ""
        })
        
        print(f"🤖 Answer: {response.json()['answer']}")

if __name__ == "__main__":
    print("Choose test type:")
    print("1. Content Generation")
    print("2. Q&A System")
    
    choice = input("Enter choice (1/2): ")
    
    if choice == "1":
        interactive_content_test()
    elif choice == "2":
        interactive_qa_test()
```

## 🎨 Custom Test Scenarios

### Educational Domain Tests:

**Math Testing:**
- Topics: Algebra, Geometry, Calculus, Statistics
- Grade Levels: Elementary through High School
- Question Types: Word problems, step-by-step solutions

**Science Testing:**
- Topics: Biology, Chemistry, Physics, Earth Science
- Experiments: Lab procedures, hypothesis testing
- Concepts: Scientific method, data analysis

**Language Arts Testing:**
- Reading comprehension passages
- Writing prompts and essays
- Grammar and vocabulary exercises

**History Testing:**
- Historical events and timelines
- Biographical information
- Cause and effect relationships

### Computer Vision Testing:

**Document Types to Test:**
- Textbook pages
- Handwritten assignments  
- Mathematical equations
- Science diagrams
- Historical documents
- Foreign language texts

**Image Quality Tests:**
- High resolution vs. low resolution
- Different lighting conditions
- Various angles and orientations
- Handwriting styles

## 📊 Monitoring Your Tests

1. **Real-time Metrics:** Visit http://localhost:8001/metrics
2. **API Documentation:** Visit http://localhost:8001/docs
3. **Health Check:** Visit http://localhost:8001/health

## 🔧 Advanced Testing

### Load Testing:
```python
import concurrent.futures
import requests
import time

def load_test_qa(num_requests=10):
    def single_request():
        response = requests.post("http://localhost:8001/api/nlp/qa", json={
            "question": "What is machine learning?",
            "context": "Educational AI systems"
        })
        return response.status_code
    
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(single_request) for _ in range(num_requests)]
        results = [future.result() for future in futures]
    
    end_time = time.time()
    
    print(f"Completed {num_requests} requests in {end_time - start_time:.2f} seconds")
    print(f"Success rate: {results.count(200)/len(results)*100:.1f}%")

load_test_qa(50)
```

### Error Testing:
```python
# Test with invalid inputs
def test_error_handling():
    # Test with missing fields
    response = requests.post("http://localhost:8001/api/nlp/qa", json={})
    print(f"Empty request: {response.status_code}")
    
    # Test with invalid grade level
    response = requests.post("http://localhost:8001/api/nlp/generate-content", json={
        "topic": "Math",
        "grade_level": "invalid",
        "subject": "Math",
        "content_type": "lesson_plan"
    })
    print(f"Invalid grade: {response.status_code}")
```

## 🎯 Best Practices for Testing

1. **Start Simple:** Test basic functionality first
2. **Use Realistic Inputs:** Test with actual educational content
3. **Test Edge Cases:** Empty inputs, very long text, special characters
4. **Monitor Performance:** Check response times and success rates
5. **Test All Endpoints:** Don't forget Computer Vision and metrics APIs
6. **Document Results:** Keep track of what works and what doesn't

## 🚀 Ready to Test!

The platform is running at http://localhost:8001 and ready for your custom inputs!

Choose your preferred testing method and start exploring the EdTech AI capabilities! 🎓✨