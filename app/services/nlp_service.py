"""
NLP Services for EdTech AI Platform
Handles text generation, question answering, and summarization
"""

import os
import time
from typing import Dict, List, Optional, Any
import openai
from transformers import pipeline, AutoTokenizer, AutoModelForQuestionAnswering
import torch
from loguru import logger


class NLPService:
    """Comprehensive NLP service handling multiple text-based AI tasks."""
    
    def __init__(self, openai_api_key: Optional[str] = None, hf_api_key: Optional[str] = None):
        """Initialize NLP service with API keys and models."""
        
        # Set up OpenAI
        if openai_api_key:
            openai.api_key = openai_api_key
            self.openai_available = True
        else:
            self.openai_available = False
            logger.warning("OpenAI API key not provided - OpenAI features disabled")
        
        # Initialize Hugging Face models
        try:
            # Summarization model
            self.summarizer = pipeline(
                "summarization",
                model="facebook/bart-large-cnn",
                device=0 if torch.cuda.is_available() else -1
            )
            
            # Question Answering model
            self.qa_pipeline = pipeline(
                "question-answering",
                model="distilbert-base-cased-distilled-squad",
                device=0 if torch.cuda.is_available() else -1
            )
            
            # Text classification for educational content
            self.classifier = pipeline(
                "text-classification",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest",
                device=0 if torch.cuda.is_available() else -1
            )
            
            self.hf_available = True
            logger.info("Hugging Face models loaded successfully")
            
        except Exception as e:
            self.hf_available = False
            logger.error(f"Failed to load Hugging Face models: {e}")
    
    
    async def generate_educational_content(
        self, 
        topic: str, 
        level: str = "intermediate",
        content_type: str = "explanation",
        max_tokens: int = 500
    ) -> Dict[str, Any]:
        """
        Generate educational content using OpenAI GPT models.
        
        Args:
            topic: Subject topic to generate content about
            level: Difficulty level (beginner, intermediate, advanced)
            content_type: Type of content (explanation, example, quiz, summary)
            max_tokens: Maximum tokens to generate
            
        Returns:
            Dictionary with generated content and metadata
        """
        start_time = time.time()
        
        if not self.openai_available:
            return {
                "error": "OpenAI service not available",
                "content": None,
                "metadata": {"processing_time": 0}
            }
        
        try:
            # Craft educational prompt based on content type
            prompts = {
                "explanation": f"Provide a clear, {level}-level explanation of {topic}. Include key concepts and examples.",
                "example": f"Give practical examples and use cases for {topic} at {level} level.",
                "quiz": f"Create {level}-level quiz questions about {topic} with multiple choice answers.",
                "summary": f"Summarize the key points about {topic} for {level} learners."
            }
            
            prompt = prompts.get(content_type, prompts["explanation"])
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert educational content creator. Provide clear, engaging, and pedagogically sound content."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=max_tokens,
                temperature=0.7,
                presence_penalty=0.1
            )
            
            content = response.choices[0].message.content
            processing_time = time.time() - start_time
            
            return {
                "content": content,
                "topic": topic,
                "level": level,
                "content_type": content_type,
                "metadata": {
                    "processing_time": processing_time,
                    "tokens_used": response.usage.total_tokens if response.usage else 0,
                    "model": "gpt-3.5-turbo"
                }
            }
            
        except Exception as e:
            logger.error(f"Content generation error: {e}")
            return {
                "error": str(e),
                "content": None,
                "metadata": {"processing_time": time.time() - start_time}
            }
    
    
    async def answer_question(
        self, 
        question: str, 
        context: str = "", 
        use_openai: bool = True
    ) -> Dict[str, Any]:
        """
        Answer student questions using either OpenAI or Hugging Face models.
        
        Args:
            question: Student's question
            context: Optional context or reference material
            use_openai: Whether to use OpenAI (True) or Hugging Face (False)
            
        Returns:
            Dictionary with answer and confidence metrics
        """
        start_time = time.time()
        
        try:
            if use_openai and self.openai_available:
                # Use OpenAI for more comprehensive answers
                system_prompt = "You are a knowledgeable tutor. Provide clear, accurate answers to student questions. If you're not certain about something, say so."
                user_prompt = f"Question: {question}"
                if context:
                    user_prompt += f"\nContext: {context}"
                
                response = openai.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    max_tokens=300,
                    temperature=0.3
                )
                
                answer = response.choices[0].message.content
                processing_time = time.time() - start_time
                
                return {
                    "answer": answer,
                    "confidence": 0.85,  # OpenAI generally high confidence
                    "source": "OpenAI GPT-3.5",
                    "metadata": {
                        "processing_time": processing_time,
                        "tokens_used": response.usage.total_tokens if response.usage else 0
                    }
                }
                
            elif self.hf_available and context:
                # Use Hugging Face QA model with context
                result = self.qa_pipeline(question=question, context=context)
                processing_time = time.time() - start_time
                
                return {
                    "answer": result["answer"],
                    "confidence": result["score"],
                    "source": "DistilBERT QA",
                    "metadata": {
                        "processing_time": processing_time,
                        "start_position": result.get("start", 0),
                        "end_position": result.get("end", 0)
                    }
                }
            
            else:
                return {
                    "error": "No suitable QA service available or missing context for Hugging Face model",
                    "answer": None,
                    "metadata": {"processing_time": time.time() - start_time}
                }
                
        except Exception as e:
            logger.error(f"Question answering error: {e}")
            return {
                "error": str(e),
                "answer": None,
                "metadata": {"processing_time": time.time() - start_time}
            }
    
    
    async def summarize_content(
        self, 
        text: str, 
        max_length: int = 150, 
        min_length: int = 30
    ) -> Dict[str, Any]:
        """
        Summarize educational content using BART model.
        
        Args:
            text: Text to summarize
            max_length: Maximum summary length
            min_length: Minimum summary length
            
        Returns:
            Dictionary with summary and metadata
        """
        start_time = time.time()
        
        if not self.hf_available:
            return {
                "error": "Summarization service not available",
                "summary": None,
                "metadata": {"processing_time": 0}
            }
        
        try:
            # Handle long texts by chunking
            if len(text) > 1024:
                text = text[:1024]  # Truncate for demo purposes
            
            summary_result = self.summarizer(
                text,
                max_length=max_length,
                min_length=min_length,
                do_sample=False
            )
            
            processing_time = time.time() - start_time
            
            return {
                "summary": summary_result[0]["summary_text"],
                "original_length": len(text),
                "summary_length": len(summary_result[0]["summary_text"]),
                "compression_ratio": len(summary_result[0]["summary_text"]) / len(text),
                "metadata": {
                    "processing_time": processing_time,
                    "model": "facebook/bart-large-cnn"
                }
            }
            
        except Exception as e:
            logger.error(f"Summarization error: {e}")
            return {
                "error": str(e),
                "summary": None,
                "metadata": {"processing_time": time.time() - start_time}
            }
    
    
    async def assess_student_response(
        self, 
        question: str, 
        student_answer: str, 
        reference_answer: str = ""
    ) -> Dict[str, Any]:
        """
        Assess and grade student responses using AI.
        
        Args:
            question: The original question
            student_answer: Student's response
            reference_answer: Optional reference answer for comparison
            
        Returns:
            Assessment with score and feedback
        """
        start_time = time.time()
        
        if not self.openai_available:
            return {
                "error": "Assessment service not available",
                "assessment": None,
                "metadata": {"processing_time": 0}
            }
        
        try:
            assessment_prompt = f"""
            As an educational AI assistant, assess this student response:
            
            Question: {question}
            Student Answer: {student_answer}
            {f"Reference Answer: {reference_answer}" if reference_answer else ""}
            
            Provide:
            1. Score (0-100)
            2. Strengths in the answer
            3. Areas for improvement
            4. Specific feedback
            
            Format your response as:
            Score: [number]
            Strengths: [list]
            Improvements: [list]
            Feedback: [detailed feedback]
            """
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a fair and constructive educational assessor."},
                    {"role": "user", "content": assessment_prompt}
                ],
                max_tokens=400,
                temperature=0.3
            )
            
            assessment = response.choices[0].message.content
            processing_time = time.time() - start_time
            
            # Parse score from response (basic parsing)
            score = 0
            if "Score:" in assessment:
                try:
                    score_line = [line for line in assessment.split('\n') if 'Score:' in line][0]
                    score = int(''.join(filter(str.isdigit, score_line)))
                except:
                    score = 75  # Default score if parsing fails
            
            return {
                "assessment": assessment,
                "score": score,
                "question": question,
                "student_answer": student_answer,
                "metadata": {
                    "processing_time": processing_time,
                    "tokens_used": response.usage.total_tokens if response.usage else 0
                }
            }
            
        except Exception as e:
            logger.error(f"Assessment error: {e}")
            return {
                "error": str(e),
                "assessment": None,
                "metadata": {"processing_time": time.time() - start_time}
            }