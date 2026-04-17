# Render deployment - AI Agent
import os
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel

app = FastAPI(title="AI Agent - Render Deployment")

class QuestionRequest(BaseModel):
    question: str

# Mock LLM response
def get_mock_response(question: str) -> str:
    return f"I received your question: '{question}'. This is a mock response from the AI agent."

@app.get("/")
def root():
    return {"message": "AI Agent is running on Render!", "environment": "production"}

@app.get("/health")
def health():
    return {"status": "healthy", "service": "ai-agent"}

@app.post("/ask")
def ask_question(request: QuestionRequest, x_api_key: str = Header(...)):
    """Ask the AI agent a question"""
    # Simple API key check (get from environment)
    api_key = os.getenv("AGENT_API_KEY", "demo-key")
    if x_api_key != api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    
    response = get_mock_response(request.question)
    return {"question": request.question, "answer": response}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)