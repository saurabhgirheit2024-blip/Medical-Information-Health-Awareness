import os

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
OLLAMA_TIMEOUT = float(os.getenv("OLLAMA_TIMEOUT", "180"))

app = FastAPI(
    title="Medical GenAI Chatbot API",
    description="AI-powered medical information and health awareness assistant",
    version="1.1.0",
)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)


@app.get("/")
def home() -> dict[str, str]:
    return {
        "message": "Medical GenAI API is running!",
        "model": OLLAMA_MODEL,
        "status": "active",
    }


@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, str]:
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=422, detail="Question cannot be blank.")

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json={
                "model": OLLAMA_MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a medical information and health awareness "
                            "assistant. Provide general, evidence-based educational "
                            "information. Never diagnose diseases, prescribe medicines "
                            "or recommend dosages. Explain uncertainty. For possible "
                            "emergencies, advise immediate professional medical care."
                        ),
                    },
                    {"role": "user", "content": question},
                ],
                "stream": False,
            },
            timeout=OLLAMA_TIMEOUT,
        )
        response.raise_for_status()
    except requests.exceptions.Timeout as error:
        raise HTTPException(
            status_code=504,
            detail="The AI model did not respond before the timeout.",
        ) from error
    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail="The AI model is unavailable. Check that Ollama is running.",
        ) from error

    try:
        result = response.json()
        answer = result["message"]["content"]
    except (ValueError, KeyError, TypeError) as error:
        raise HTTPException(
            status_code=502,
            detail="Ollama returned an invalid response.",
        ) from error

    if not isinstance(answer, str) or not answer.strip():
        raise HTTPException(
            status_code=502,
            detail="Ollama returned an empty answer.",
        )

    return {"question": question, "answer": answer, "model": OLLAMA_MODEL}
