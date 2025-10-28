#!/usr/bin/env python3
"""
Simple cURL Test Examples for EdTech AI Platform
Copy and paste these commands into your terminal to test with custom inputs
"""

print("""
🎓 EdTech AI Platform - cURL Testing Examples
============================================

Make sure the server is running first:
cd /Users/rramanathan/Documents/Learning/API/Assignment/edtech-ai-platform
python3 start_server.py

Then copy and paste any of these commands to test:

1. 📝 Content Generation Test:
""")

content_test = '''curl -X POST "http://localhost:8001/api/nlp/generate-content" \\
     -H "Content-Type: application/json" \\
     -d '{
       "topic": "Photosynthesis",
       "grade_level": "7",
       "subject": "Biology",
       "content_type": "lesson_plan"
     }' '''

print(content_test)

print("""

2. 🤔 Q&A System Test:
""")

qa_test = '''curl -X POST "http://localhost:8001/api/nlp/qa" \\
     -H "Content-Type: application/json" \\
     -d '{
       "question": "What is the water cycle?",
       "context": "Elementary science lesson"
     }' '''

print(qa_test)

print("""

3. 📄 Text Summarization Test:
""")

summary_test = '''curl -X POST "http://localhost:8001/api/nlp/summarize" \\
     -H "Content-Type: application/json" \\
     -d '{
       "text": "Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to create oxygen and energy in the form of sugar. This process is essential for life on Earth.",
       "max_length": 50
     }' '''

print(summary_test)

print("""

4. 📝 Assessment Generation Test:
""")

assessment_test = '''curl -X POST "http://localhost:8001/api/nlp/generate-assessment" \\
     -H "Content-Type: application/json" \\
     -d '{
       "topic": "Algebra",
       "difficulty": "intermediate",
       "question_type": "multiple_choice",
       "num_questions": 3
     }' '''

print(assessment_test)

print("""

5. 📊 Check Metrics:
""")

metrics_test = '''curl "http://localhost:8001/metrics"'''

print(metrics_test)

print("""

6. ✅ Health Check:
""")

health_test = '''curl "http://localhost:8001/health"'''

print(health_test)

print("""

🎯 Customize Your Tests:
=======================

Replace these values with your own:
• topic: "Your custom topic"
• grade_level: "K" or "1" through "12"  
• subject: "Math", "Science", "English", "History", etc.
• question: "Your educational question"
• text: "Your text to summarize"
• difficulty: "beginner", "intermediate", "advanced"

📱 Web Interface:
================
For easier testing, open: http://localhost:8001

📚 API Documentation:
====================
Full API docs: http://localhost:8001/docs

Happy testing! 🚀
""")