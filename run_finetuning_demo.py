#!/usr/bin/env python3
"""
EdTech AI Platform - Fine-tuning Demonstration Script
Run this script to see the complete fine-tuning process
"""

import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from app.services.dataset_service import demonstrate_fine_tuning


def main():
    """Main demonstration function."""
    print("🎓 EdTech AI Platform - Fine-tuning Demonstration")
    print("=" * 60)
    print()
    
    try:
        # Run the fine-tuning demonstration
        results = demonstrate_fine_tuning()
        
        print("\n" + "=" * 60)
        print("✅ Fine-tuning demonstration completed successfully!")
        print()
        print("📊 Results Summary:")
        print(f"   QA Model: {results['evaluations']['qa']['f1_score']:.1%} F1 Score")
        print(f"   Classification Model: {results['evaluations']['classification']['accuracy']:.1%} Accuracy")
        print()
        print("📁 Generated Files:")
        print("   - data/educational_qa_dataset.json")
        print("   - data/educational_classification_dataset.json")  
        print("   - models/educational-qa-model_info.json")
        print("   - models/educational-classifier_info.json")
        print()
        print("🚀 Next Steps:")
        print("   1. Start the web server: python app/main.py")
        print("   2. Open browser: http://localhost:8000")
        print("   3. Test the AI services in the web interface")
        print("   4. Monitor metrics: http://localhost:8000/metrics")
        
    except Exception as e:
        print(f"❌ Error during demonstration: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()