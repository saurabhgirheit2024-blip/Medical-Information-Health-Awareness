
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

# Create our own API
app = FastAPI(
    title="Medical GenAI Chatbot API",
    description="AI-powered medical information and health awareness assistant",
    version="1.0.0"
)

# Request format
class ChatRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Medical GenAI API is running!",
        "model": "Llama 3.2 3B",
        "status": "active"
    }


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3.2:3b",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a medical information and health "
                            "awareness assistant. Provide general, "
                            "evidence-based educational information. "
                            "Never diagnose diseases, prescribe medicines "
                            "or recommend dosages. Explain uncertainty. "
                            "For possible emergencies, advise immediate "
                            "professional medical care."
                        )
                    },
                    {
                        "role": "user",
                        "content": request.question
                    }
                ],
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()
        result = response.json()

        return {
            "question": request.question,
            "answer": result["message"]["content"],
            "model": "llama3.2:3b"
        }

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail=f"AI model is unavailable: {str(error)}"
        )
