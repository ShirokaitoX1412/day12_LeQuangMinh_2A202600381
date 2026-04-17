"""
Mock LLM Module - Simulates OpenAI GPT responses

Provides realistic responses without requiring API keys or incurring costs.
"""
import random
import time

def ask(question: str, model: str = "gpt-4o-mini") -> str:
    """
    Mock LLM that simulates GPT responses.
    
    Args:
        question: User's question
        model: Model name (for compatibility)
    
    Returns:
        Realistic-looking response
    """
    # Simulate processing time
    time.sleep(random.uniform(0.1, 0.3))
    
    # Token estimation (rough)
    input_tokens = len(question.split()) * 1.3
    output_tokens = random.randint(50, 150)
    
    # Generate contextual response
    question_lower = question.lower()
    
    if "hello" in question_lower or "hi" in question_lower:
        responses = [
            "Hello! How can I help you today?",
            "Hi there! What would you like to know?",
            "Hello! I'm ready to assist with your questions.",
        ]
    elif "weather" in question_lower:
        responses = [
            "I don't have access to real-time weather data, but you can check your local weather service.",
            "Weather information requires external APIs. Please check a weather app or website.",
            "I can help with general weather concepts, but not current conditions.",
        ]
    elif "code" in question_lower or "programming" in question_lower:
        responses = [
            "That's a great programming question! Let me provide some guidance.",
            "For coding questions, I recommend checking documentation and testing thoroughly.",
            "Programming best practices include clean code, proper testing, and version control.",
        ]
    elif "ai" in question_lower or "artificial intelligence" in question_lower:
        responses = [
            "AI is a fascinating field that's rapidly evolving. What specific aspect interests you?",
            "Artificial intelligence encompasses machine learning, natural language processing, and more.",
            "AI systems like me are designed to assist with information and tasks.",
        ]
    else:
        responses = [
            f"That's an interesting question about '{question[:30]}...'. Let me think about that.",
            "Based on my knowledge, I can provide some insights on this topic.",
            "This is a complex question. Here's what I can tell you:",
        ]
    
    return random.choice(responses)

def estimate_tokens(text: str) -> int:
    """Estimate token count for text."""
    return int(len(text.split()) * 1.3)

def calculate_cost(input_tokens: int, output_tokens: int, model: str = "gpt-4o-mini") -> float:
    """Calculate API cost in USD."""
    # GPT-4o-mini pricing
    input_cost = (input_tokens / 1000) * 0.00015  # $0.15/1M input
    output_cost = (output_tokens / 1000) * 0.0006   # $0.60/1M output
    return round(input_cost + output_cost, 6)