#!/usr/bin/env python3
"""
Quick Custom Input Testing Examples
Demonstrates how to test the EdTech AI Platform with your own inputs
"""

import urllib.request
import urllib.parse
import json

def test_with_custom_input():
    """Interactive testing with custom inputs"""
    
    print("🎓 EdTech AI Platform - Custom Input Testing")
    print("=" * 50)
    
    base_url = "http://localhost:8001"
    
    # Test 1: Custom Content Generation
    print("\n1. 📝 Testing Content Generation")
    print("   Enter your custom inputs:")
    
    topic = input("   Topic: ") or "Climate Change"
    level = input("   Level (beginner/intermediate/advanced): ") or "intermediate"
    content_type = input("   Type (explanation/example/quiz/summary): ") or "explanation"
    
    content_data = {
        "topic": topic,
        "level": level,
        "content_type": content_type
    }
    
    try:
        req = urllib.request.Request(
            f"{base_url}/api/nlp/generate-content",
            data=json.dumps(content_data).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            print(f"\n   ✅ Generated Content:")
            print(f"   {result['content']}")
            print(f"   📊 Processing time: {result['metadata']['processing_time']}s")
    
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 2: Custom Q&A
    print("\n\n2. 🤔 Testing Q&A System")
    
    question = input("   Your question: ") or "What is renewable energy?"
    context = input("   Context (optional): ") or ""
    
    qa_data = {
        "question": question,
        "context": context
    }
    
    try:
        req = urllib.request.Request(
            f"{base_url}/api/nlp/ask-question",
            data=json.dumps(qa_data).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            print(f"\n   ✅ Answer:")
            print(f"   {result['answer']}")
            print(f"   📊 Confidence: {result['confidence']}")
    
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 3: Metrics
    print("\n\n3. 📊 Current System Metrics")
    
    try:
        with urllib.request.urlopen(f"{base_url}/metrics") as response:
            metrics = json.loads(response.read().decode('utf-8'))
            print("   ✅ Live Metrics:")
            for key, value in metrics.items():
                if isinstance(value, dict):
                    print(f"   📈 {key.title()}:")
                    for k, v in value.items():
                        print(f"      • {k}: {v}")
                else:
                    print(f"   📈 {key}: {value}")
    
    except Exception as e:
        print(f"   ❌ Error: {e}")

def show_example_tests():
    """Show example test commands"""
    print("\n🧪 Example Test Commands You Can Run:")
    print("=" * 40)
    
    examples = [
        {
            "name": "Math Lesson for Grade 8",
            "endpoint": "/api/nlp/generate-content",
            "data": {"topic": "Quadratic Equations", "level": "intermediate", "content_type": "explanation"}
        },
        {
            "name": "Science Quiz Generation",
            "endpoint": "/api/nlp/generate-content", 
            "data": {"topic": "Photosynthesis", "level": "beginner", "content_type": "quiz"}
        },
        {
            "name": "History Q&A",
            "endpoint": "/api/nlp/ask-question",
            "data": {"question": "What caused World War I?", "context": "High school history lesson"}
        },
        {
            "name": "Computer Science Example",
            "endpoint": "/api/nlp/generate-content",
            "data": {"topic": "Python Programming", "level": "advanced", "content_type": "example"}
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['name']}:")
        cmd = f"""curl -X POST "http://localhost:8001{example['endpoint']}" \\
     -H "Content-Type: application/json" \\
     -d '{json.dumps(example['data'])}'"""
        print(f"   {cmd}")

def main():
    """Main function"""
    print("Choose testing mode:")
    print("1. Interactive custom input testing")
    print("2. Show example commands")
    print("3. Both")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice in ["1", "3"]:
        test_with_custom_input()
    
    if choice in ["2", "3"]:
        show_example_tests()
    
    print(f"\n🌐 Web Interface: http://localhost:8001")
    print(f"📚 API Docs: http://localhost:8001/docs")
    print(f"📊 Metrics: http://localhost:8001/metrics")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Testing interrupted!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure the server is running: python3 start_server.py")