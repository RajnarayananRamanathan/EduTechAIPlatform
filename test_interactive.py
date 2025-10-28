#!/usr/bin/env python3
"""
Interactive Test Script for EdTech AI Platform
Run this script to test the platform with your custom inputs
"""

import requests
import json
import os
import sys

BASE_URL = "http://localhost:8001"

def check_server():
    """Check if the server is running"""
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running!")
            return True
    except requests.exceptions.RequestException:
        print("❌ Server is not running!")
        print("Please start the server first: python3 start_server.py")
        return False

def test_content_generation():
    """Interactive content generation test"""
    print("\n🎓 Content Generation Test")
    print("=" * 40)
    
    print("\nAvailable subjects: Math, Science, English, History, Art, Music")
    print("Grade levels: K, 1-12")
    print("Content types: lesson_plan, quiz, summary, worksheet")
    
    topic = input("\n📝 Enter topic: ").strip()
    if not topic:
        topic = "Solar System"
        print(f"Using default topic: {topic}")
    
    grade = input("📚 Enter grade level (K-12): ").strip()
    if not grade:
        grade = "5"
        print(f"Using default grade: {grade}")
    
    subject = input("🔬 Enter subject: ").strip()
    if not subject:
        subject = "Science"
        print(f"Using default subject: {subject}")
    
    content_type = input("📄 Enter content type: ").strip()
    if not content_type:
        content_type = "lesson_plan"
        print(f"Using default type: {content_type}")
    
    print("\n🔄 Generating content...")
    
    try:
        response = requests.post(f"{BASE_URL}/api/nlp/generate-content", json={
            "topic": topic,
            "grade_level": grade,
            "subject": subject,
            "content_type": content_type
        }, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ Content Generated Successfully!")
            print("=" * 50)
            print(f"📖 Content: {result.get('content', 'No content returned')}")
            print(f"⏱️  Response Time: {result.get('response_time', 'N/A')}s")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")

def test_qa_system():
    """Interactive Q&A system test"""
    print("\n🤔 Q&A System Test")
    print("=" * 40)
    
    print("\nExample questions:")
    print("• What is photosynthesis?")
    print("• How do you solve quadratic equations?")
    print("• What caused World War I?")
    print("• Explain the water cycle")
    
    while True:
        question = input("\n❓ Enter your question (or 'back' to return): ").strip()
        
        if question.lower() in ['back', 'exit', 'quit']:
            break
        
        if not question:
            question = "What is machine learning?"
            print(f"Using default question: {question}")
        
        context = input("📄 Enter context (optional): ").strip()
        
        print("\n🔄 Processing question...")
        
        try:
            response = requests.post(f"{BASE_URL}/api/nlp/qa", json={
                "question": question,
                "context": context
            }, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                print("\n✅ Answer Generated!")
                print("=" * 50)
                print(f"❓ Question: {question}")
                print(f"🤖 Answer: {result.get('answer', 'No answer returned')}")
                print(f"📊 Confidence: {result.get('confidence', 'N/A')}%")
                print(f"⏱️  Response Time: {result.get('response_time', 'N/A')}s")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
        
        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed: {e}")

def test_text_summarization():
    """Interactive text summarization test"""
    print("\n📄 Text Summarization Test")
    print("=" * 40)
    
    print("\nYou can:")
    print("1. Enter your own text")
    print("2. Use a sample educational text")
    
    choice = input("\nChoose option (1/2): ").strip()
    
    if choice == "2":
        text = """
        Photosynthesis is the process by which plants use sunlight, water, and carbon dioxide to create oxygen and energy in the form of sugar. During photosynthesis, plants take in carbon dioxide from the air. Water is absorbed by the plant's roots. Chlorophyll, the green pigment in plants, captures light energy from the sun. This energy is used to convert carbon dioxide and water into glucose (sugar) and oxygen. The glucose serves as food for the plant, while oxygen is released into the atmosphere as a byproduct. This process is essential for life on Earth because it produces the oxygen that animals and humans need to breathe, and it removes carbon dioxide from the atmosphere.
        """
        print("Using sample text about photosynthesis...")
    else:
        text = input("\n📝 Enter text to summarize: ").strip()
        if not text:
            print("No text entered. Using sample text...")
            text = "Machine learning is a subset of artificial intelligence that enables computers to learn and improve from experience without being explicitly programmed."
    
    max_length = input("📏 Enter max summary length (50-200): ").strip()
    if not max_length or not max_length.isdigit():
        max_length = 100
        print(f"Using default length: {max_length}")
    else:
        max_length = int(max_length)
    
    print("\n🔄 Summarizing text...")
    
    try:
        response = requests.post(f"{BASE_URL}/api/nlp/summarize", json={
            "text": text,
            "max_length": max_length
        }, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ Summary Generated!")
            print("=" * 50)
            print(f"📖 Original Length: {len(text.split())} words")
            print(f"📄 Summary: {result.get('summary', 'No summary returned')}")
            print(f"📏 Summary Length: {len(result.get('summary', '').split())} words")
            print(f"⏱️  Response Time: {result.get('response_time', 'N/A')}s")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")

def test_assessment_generation():
    """Interactive assessment generation test"""
    print("\n📝 Assessment Generation Test")
    print("=" * 40)
    
    topic = input("\n📚 Enter topic for assessment: ").strip()
    if not topic:
        topic = "Algebra"
        print(f"Using default topic: {topic}")
    
    difficulty = input("⚡ Enter difficulty (beginner/intermediate/advanced): ").strip()
    if not difficulty:
        difficulty = "intermediate"
        print(f"Using default difficulty: {difficulty}")
    
    question_type = input("❓ Enter question type (multiple_choice/short_answer/essay): ").strip()
    if not question_type:
        question_type = "multiple_choice"
        print(f"Using default type: {question_type}")
    
    num_questions = input("🔢 Enter number of questions (1-10): ").strip()
    if not num_questions or not num_questions.isdigit():
        num_questions = 5
        print(f"Using default number: {num_questions}")
    else:
        num_questions = int(num_questions)
    
    print("\n🔄 Generating assessment...")
    
    try:
        response = requests.post(f"{BASE_URL}/api/nlp/generate-assessment", json={
            "topic": topic,
            "difficulty": difficulty,
            "question_type": question_type,
            "num_questions": num_questions
        }, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ Assessment Generated!")
            print("=" * 50)
            questions = result.get('questions', [])
            for i, q in enumerate(questions, 1):
                print(f"\n{i}. {q.get('question', 'No question')}")
                if q.get('options'):
                    for opt in q['options']:
                        print(f"   {opt}")
                if q.get('answer'):
                    print(f"   Answer: {q['answer']}")
            print(f"\n⏱️  Response Time: {result.get('response_time', 'N/A')}s")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")

def view_metrics():
    """Display current system metrics"""
    print("\n📊 System Metrics")
    print("=" * 40)
    
    try:
        response = requests.get(f"{BASE_URL}/metrics", timeout=5)
        
        if response.status_code == 200:
            metrics = response.json()
            print("\n✅ Current Metrics:")
            print("=" * 30)
            for key, value in metrics.items():
                print(f"📈 {key.replace('_', ' ').title()}: {value}")
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")

def main():
    """Main interactive menu"""
    print("🎓 EdTech AI Platform - Interactive Testing")
    print("=" * 50)
    
    if not check_server():
        return
    
    while True:
        print("\n🎯 Choose a test:")
        print("1. 📝 Content Generation")
        print("2. 🤔 Q&A System")
        print("3. 📄 Text Summarization")
        print("4. 📝 Assessment Generation")
        print("5. 📊 View Metrics")
        print("6. 🌐 Open Web Interface")
        print("7. 🚪 Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            test_content_generation()
        elif choice == "2":
            test_qa_system()
        elif choice == "3":
            test_text_summarization()
        elif choice == "4":
            test_assessment_generation()
        elif choice == "5":
            view_metrics()
        elif choice == "6":
            print(f"\n🌐 Open this URL in your browser: {BASE_URL}")
            print("📚 API Documentation: http://localhost:8001/docs")
        elif choice == "7":
            print("\n👋 Thanks for testing the EdTech AI Platform!")
            break
        else:
            print("❌ Invalid choice. Please try again.")
        
        input("\n⏸️  Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Testing interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")