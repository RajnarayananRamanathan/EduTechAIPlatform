#!/usr/bin/env python3
"""
Basic Test Script - No External Dependencies
Tests the EdTech AI Platform using only built-in Python libraries
"""

import urllib.request
import urllib.parse
import json
import sys

BASE_URL = "http://localhost:8001"

def make_request(url, data=None, method="GET"):
    """Make HTTP request using built-in urllib"""
    try:
        if data:
            # POST request
            data_encoded = json.dumps(data).encode('utf-8')
            req = urllib.request.Request(url, data=data_encoded, method=method)
            req.add_header('Content-Type', 'application/json')
        else:
            # GET request
            req = urllib.request.Request(url, method=method)
        
        with urllib.request.urlopen(req, timeout=10) as response:
            return {
                'status': response.status,
                'data': json.loads(response.read().decode('utf-8'))
            }
    except Exception as e:
        return {
            'status': 'error',
            'data': str(e)
        }

def test_health():
    """Test if server is running"""
    print("🔍 Testing server health...")
    result = make_request(f"{BASE_URL}/health")
    
    if result['status'] == 200:
        print("✅ Server is healthy!")
        return True
    else:
        print(f"❌ Server not responding: {result['data']}")
        return False

def test_content_generation():
    """Test content generation with sample data"""
    print("\n📝 Testing Content Generation...")
    
    test_data = {
        "topic": "Solar System",
        "grade_level": "5",
        "subject": "Science",
        "content_type": "lesson_plan"
    }
    
    result = make_request(f"{BASE_URL}/api/nlp/generate-content", test_data, "POST")
    
    if result['status'] == 200:
        print("✅ Content generation successful!")
        print(f"📖 Generated content preview: {result['data'].get('content', '')[:100]}...")
    else:
        print(f"❌ Content generation failed: {result['data']}")

def test_qa_system():
    """Test Q&A system with sample question"""
    print("\n🤔 Testing Q&A System...")
    
    test_data = {
        "question": "What is photosynthesis?",
        "context": "Basic biology for middle school students"
    }
    
    result = make_request(f"{BASE_URL}/api/nlp/qa", test_data, "POST")
    
    if result['status'] == 200:
        print("✅ Q&A system successful!")
        print(f"🤖 Answer: {result['data'].get('answer', '')}")
    else:
        print(f"❌ Q&A system failed: {result['data']}")

def test_summarization():
    """Test text summarization with sample text"""
    print("\n📄 Testing Text Summarization...")
    
    sample_text = """
    Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide 
    to create oxygen and energy in the form of sugar. During photosynthesis, plants take 
    in carbon dioxide from the air and water from their roots. The chlorophyll in plant 
    leaves captures light energy from the sun. This energy converts the carbon dioxide 
    and water into glucose and oxygen. The glucose serves as food for the plant, while 
    oxygen is released into the atmosphere.
    """
    
    test_data = {
        "text": sample_text.strip(),
        "max_length": 50
    }
    
    result = make_request(f"{BASE_URL}/api/nlp/summarize", test_data, "POST")
    
    if result['status'] == 200:
        print("✅ Text summarization successful!")
        print(f"📄 Summary: {result['data'].get('summary', '')}")
    else:
        print(f"❌ Text summarization failed: {result['data']}")

def test_metrics():
    """Check system metrics"""
    print("\n📊 Testing Metrics...")
    
    result = make_request(f"{BASE_URL}/metrics")
    
    if result['status'] == 200:
        print("✅ Metrics retrieved successfully!")
        for key, value in result['data'].items():
            print(f"   📈 {key}: {value}")
    else:
        print(f"❌ Metrics retrieval failed: {result['data']}")

def interactive_test():
    """Simple interactive test with user input"""
    print("\n🎯 Interactive Test Mode")
    print("=" * 30)
    
    while True:
        print("\nEnter a custom question to test the Q&A system:")
        print("(or type 'exit' to quit)")
        
        question = input("❓ Your question: ").strip()
        
        if question.lower() in ['exit', 'quit']:
            break
        
        if not question:
            print("Please enter a question!")
            continue
        
        print(f"\n🔄 Processing: {question}")
        
        result = make_request(f"{BASE_URL}/api/nlp/qa", {
            "question": question,
            "context": ""
        }, "POST")
        
        if result['status'] == 200:
            print(f"🤖 Answer: {result['data'].get('answer', 'No answer provided')}")
        else:
            print(f"❌ Error: {result['data']}")

def main():
    """Main test function"""
    print("🎓 EdTech AI Platform - Basic Testing")
    print("=" * 40)
    
    # Check if server is running
    if not test_health():
        print("\n💡 To start the server:")
        print("cd /Users/rramanathan/Documents/Learning/API/Assignment/edtech-ai-platform")
        print("python3 start_server.py")
        return
    
    print("\n🧪 Running automated tests...")
    
    # Run basic tests
    test_content_generation()
    test_qa_system() 
    test_summarization()
    test_metrics()
    
    print("\n✅ Basic tests completed!")
    
    # Ask if user wants interactive mode
    print("\n🎯 Would you like to try interactive testing? (y/n)")
    choice = input().strip().lower()
    
    if choice == 'y':
        interactive_test()
    
    print("\n🌐 For more testing options:")
    print(f"   Web Interface: {BASE_URL}")
    print(f"   API Docs: {BASE_URL}/docs") 
    print("   Run: python3 test_interactive.py")
    
    print("\n👋 Testing complete!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Testing interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Make sure the server is running: python3 start_server.py")