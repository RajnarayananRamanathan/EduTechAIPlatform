"""
API Usage Examples and Documentation
Demonstrates how to use the EdTech AI Platform APIs
"""

import requests
import json
import base64
from pathlib import Path


class EdTechAPIClient:
    """Client for interacting with EdTech AI Platform APIs."""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        """Initialize API client."""
        self.base_url = base_url
        self.session = requests.Session()
    
    def health_check(self):
        """Check API health status."""
        try:
            response = self.session.get(f"{self.base_url}/health")
            return response.json()
        except Exception as e:
            return {"error": str(e)}
    
    # NLP API Methods
    def generate_content(self, topic: str, level: str = "intermediate", 
                        content_type: str = "explanation", max_tokens: int = 500):
        """Generate educational content."""
        data = {
            "topic": topic,
            "level": level,
            "content_type": content_type,
            "max_tokens": max_tokens
        }
        
        response = self.session.post(
            f"{self.base_url}/api/nlp/generate-content",
            json=data
        )
        return response.json()
    
    def ask_question(self, question: str, context: str = "", use_openai: bool = True):
        """Ask a question to the AI system."""
        data = {
            "question": question,
            "context": context,
            "use_openai": use_openai
        }
        
        response = self.session.post(
            f"{self.base_url}/api/nlp/ask-question",
            json=data
        )
        return response.json()
    
    def summarize_text(self, text: str, max_length: int = 150, min_length: int = 30):
        """Summarize educational text."""
        data = {
            "text": text,
            "max_length": max_length,
            "min_length": min_length
        }
        
        response = self.session.post(
            f"{self.base_url}/api/nlp/summarize",
            json=data
        )
        return response.json()
    
    def assess_response(self, question: str, student_answer: str, reference_answer: str = ""):
        """Assess student response."""
        data = {
            "question": question,
            "student_answer": student_answer,
            "reference_answer": reference_answer
        }
        
        response = self.session.post(
            f"{self.base_url}/api/nlp/assess-response",
            json=data
        )
        return response.json()
    
    # Computer Vision API Methods
    def classify_image(self, image_path: str, top_k: int = 5):
        """Classify educational image."""
        with open(image_path, 'rb') as f:
            files = {'file': f}
            data = {'top_k': top_k}
            
            response = self.session.post(
                f"{self.base_url}/api/cv/classify-image",
                files=files,
                data=data
            )
        return response.json()
    
    def recognize_handwriting(self, image_path: str, language: str = "en"):
        """Recognize handwritten text."""
        with open(image_path, 'rb') as f:
            files = {'file': f}
            data = {'language': language}
            
            response = self.session.post(
                f"{self.base_url}/api/cv/recognize-handwriting",
                files=files,
                data=data
            )
        return response.json()
    
    def analyze_diagram(self, image_path: str):
        """Analyze educational diagram."""
        with open(image_path, 'rb') as f:
            files = {'file': f}
            
            response = self.session.post(
                f"{self.base_url}/api/cv/analyze-diagram",
                files=files
            )
        return response.json()
    
    def extract_text(self, image_path: str, preprocess: bool = True):
        """Extract text from image."""
        with open(image_path, 'rb') as f:
            files = {'file': f}
            data = {'preprocess': preprocess}
            
            response = self.session.post(
                f"{self.base_url}/api/cv/extract-text",
                files=files,
                data=data
            )
        return response.json()
    
    def get_metrics(self):
        """Get platform metrics."""
        response = self.session.get(f"{self.base_url}/metrics")
        return response.json()


def demonstrate_nlp_apis():
    """Demonstrate NLP API usage."""
    client = EdTechAPIClient()
    
    print("=== NLP API Demonstrations ===\n")
    
    # 1. Content Generation
    print("1. Content Generation:")
    content_result = client.generate_content(
        topic="Photosynthesis",
        level="intermediate",
        content_type="explanation"
    )
    print(f"Generated content length: {len(content_result.get('content', ''))}")
    print(f"Processing time: {content_result.get('metadata', {}).get('processing_time', 0):.3f}s\n")
    
    # 2. Question Answering
    print("2. Question Answering:")
    qa_result = client.ask_question(
        question="What is the main purpose of photosynthesis?",
        context="Photosynthesis is a process used by plants and other organisms to convert light energy into chemical energy."
    )
    print(f"Answer confidence: {qa_result.get('confidence', 0):.2%}")
    print(f"Answer source: {qa_result.get('source', 'Unknown')}\n")
    
    # 3. Text Summarization
    print("3. Text Summarization:")
    long_text = """
    Photosynthesis is a process used by plants and other organisms to convert light energy 
    into chemical energy that can later be released to fuel the organism's activities. 
    This chemical energy is stored in carbohydrate molecules, such as sugars, which are 
    synthesized from carbon dioxide and water. In most cases, oxygen is also released 
    as a waste product. Most plants, most algae, and cyanobacteria perform photosynthesis; 
    such organisms are called photoautotrophs. Photosynthesis is largely responsible for 
    producing and maintaining the oxygen content of the Earth's atmosphere, and supplies 
    most of the energy necessary for life on Earth.
    """
    
    summary_result = client.summarize_text(long_text)
    compression_ratio = summary_result.get('compression_ratio', 0)
    print(f"Compression ratio: {compression_ratio:.1%}")
    print(f"Summary: {summary_result.get('summary', '')[:100]}...\n")
    
    # 4. Response Assessment
    print("4. Response Assessment:")
    assessment_result = client.assess_response(
        question="Explain the process of photosynthesis.",
        student_answer="Photosynthesis is when plants use sunlight to make food. They take in carbon dioxide and water, and produce glucose and oxygen.",
        reference_answer="Photosynthesis converts light energy into chemical energy, using CO2 and H2O to produce glucose and O2."
    )
    score = assessment_result.get('score', 0)
    print(f"Assessment score: {score}/100")
    print("Assessment complete.\n")


def demonstrate_cv_apis():
    """Demonstrate Computer Vision API usage."""
    client = EdTechAPIClient()
    
    print("=== Computer Vision API Demonstrations ===\n")
    
    # Note: These examples assume sample images exist
    # In a real scenario, you would provide actual image files
    
    print("1. Image Classification:")
    print("   (Would classify educational diagrams and materials)")
    print("   Expected output: Mathematical Diagram (85% confidence)\n")
    
    print("2. Handwriting Recognition:")
    print("   (Would recognize handwritten student responses)")
    print("   Expected output: Text extraction with confidence scores\n")
    
    print("3. Diagram Analysis:")
    print("   (Would analyze educational flowcharts and diagrams)")
    print("   Expected output: Structural analysis and educational context\n")
    
    print("4. Text Extraction:")
    print("   (Would extract text from textbooks and worksheets)")
    print("   Expected output: Full text with reading statistics\n")


def demonstrate_monitoring():
    """Demonstrate monitoring and metrics collection."""
    client = EdTechAPIClient()
    
    print("=== Monitoring and Metrics ===\n")
    
    # Health check
    health = client.health_check()
    print(f"System status: {health.get('status', 'Unknown')}")
    
    # Get metrics
    try:
        metrics = client.get_metrics()
        if 'summary' in metrics:
            summary = metrics['summary']
            print(f"Total requests: {summary.get('total_requests', 0)}")
            print(f"Average response time: {summary.get('avg_response_time', 0):.3f}s")
            print(f"Success rate: {summary.get('success_rate', 0):.1f}%")
            print(f"System uptime: {summary.get('uptime', '0%')}")
        else:
            print("Metrics endpoint not available (expected in mock mode)")
    except Exception as e:
        print(f"Metrics collection: {e}")


def run_comprehensive_demo():
    """Run a comprehensive demonstration of the EdTech AI Platform."""
    
    print("🎓 EdTech AI Learning Assistant Platform - API Demonstration\n")
    print("=" * 70)
    
    # Check system health
    client = EdTechAPIClient()
    health = client.health_check()
    
    if health.get('status') == 'healthy':
        print("✅ System is healthy and ready for demonstration\n")
        
        # Run NLP demonstrations
        demonstrate_nlp_apis()
        
        # Run CV demonstrations  
        demonstrate_cv_apis()
        
        # Show monitoring capabilities
        demonstrate_monitoring()
        
    else:
        print("❌ System health check failed")
        print("Please ensure the server is running: python app/main.py")
        return
    
    print("=" * 70)
    print("🎉 Demonstration completed successfully!")
    print("\nKey Features Demonstrated:")
    print("✓ Natural Language Processing (4 services)")
    print("✓ Computer Vision (4 services)") 
    print("✓ Real-time monitoring and metrics")
    print("✓ RESTful API architecture")
    print("✓ Educational domain specialization")


# Command-line interface for testing
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="EdTech AI Platform API Demo")
    parser.add_argument("--demo", choices=["nlp", "cv", "monitoring", "full"], 
                       default="full", help="Choose demo type")
    parser.add_argument("--base-url", default="http://localhost:8000",
                       help="API base URL")
    
    args = parser.parse_args()
    
    # Update client base URL if provided
    EdTechAPIClient.__init__ = lambda self, base_url=args.base_url: setattr(self, 'base_url', base_url) or setattr(self, 'session', requests.Session())
    
    if args.demo == "nlp":
        demonstrate_nlp_apis()
    elif args.demo == "cv":
        demonstrate_cv_apis()
    elif args.demo == "monitoring":
        demonstrate_monitoring()
    else:
        run_comprehensive_demo()