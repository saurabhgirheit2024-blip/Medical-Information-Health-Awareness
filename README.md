# 🏥 Medical Information & Health Awareness Chatbot

An AI-powered healthcare information assistant built using **Python, FastAPI, Streamlit, and Ollama (Llama 3.2 3B)**. The chatbot provides general health information and awareness through a simple conversational interface.

## 📌 Project Overview

The Medical Information & Health Awareness Chatbot is a Generative AI-based application designed to help users understand common health topics, diseases, symptoms, and healthy lifestyle practices.

It uses a locally running Large Language Model (LLM) through Ollama and a custom FastAPI backend to generate responses to user questions. Streamlit provides an interactive and user-friendly frontend.

The main goal is to make general health information more accessible and easier to understand.

## 🎯 Problem Statement

Many people have difficulty finding simple and understandable health information. Existing medical resources can sometimes be difficult for non-technical users to understand.

This project aims to provide an interactive AI-based assistant that explains general health topics in simple language and promotes health awareness.

## 🎯 Project Objectives

- Provide accessible general health information.
- Explain common diseases and health conditions.
- Promote healthy lifestyle habits.
- Provide an interactive conversational experience.
- Support English and Marathi responses.
- Use a locally hosted AI model to reduce dependence on paid AI APIs.

## ✨ Key Features

- AI-powered conversational chatbot.
- General health awareness information.
- Information about common diseases.
- Healthy lifestyle guidance.
- Interactive chat interface.
- English and Marathi response options.
- Quick-question suggestions.
- Conversation clearing functionality.
- Local LLM integration using Ollama.
- FastAPI-based REST API.
- Medical safety warnings.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Frontend interface |
| FastAPI | Backend REST API |
| Ollama | Local LLM runtime |
| Llama 3.2 3B | AI language model |
| Requests | HTTP communication |
| Pydantic | API request validation |
| Uvicorn | FastAPI server |

## 🏗️ System Architecture

The project follows a three-layer architecture:

1. **Frontend:** Streamlit provides the user interface.
2. **Backend:** FastAPI receives user questions and communicates with Ollama.
3. **AI Model:** Llama 3.2 3B generates responses locally through Ollama.

### Architecture Flow

User → Streamlit Frontend → FastAPI Backend → Ollama → Llama 3.2 3B → Response to User

## 📂 Project Structure

```text
Medical-Information-Health-Awareness/
│
├── app.py                 # Streamlit frontend
├── main.py                # FastAPI backend
├── README.md              # Project documentation
│
├── .venv/                 # Python virtual environment
└── venv/                  # Additional local environment (if retained)
```

Virtual environment folders should not be uploaded to GitHub. Add them to `.gitignore`.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/saurabhgirheit2024-blip/Medical-Information-Health-Awareness.git
```

### 2. Open the Project Folder

```bash
cd Medical-Information-Health-Awareness
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install fastapi uvicorn requests streamlit
```

### 6. Install Ollama

Download and install Ollama:

https://ollama.com/

### 7. Download the AI Model

```bash
ollama pull llama3.2:3b
```

## ▶️ How to Run the Project

The application requires the Ollama service, FastAPI backend, and Streamlit frontend.

### Terminal 1: Ollama

Ollama usually runs as a background service on Windows. If it is not already running, start it:

```bash
ollama serve
```

### Terminal 2: FastAPI Backend

```bash
python -m uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Terminal 3: Streamlit Frontend

```bash
python -m streamlit run app.py
```

Frontend URL:

http://localhost:8501

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend status |
| POST | `/chat` | Send a question and receive an AI-generated response |

### Example API Request

```json
{
  "question": "What is blood pressure? Explain in simple English."
}
```

## 🔐 Medical Safety and Limitations

- This chatbot is designed for general health education only.
- It does not provide medical diagnoses.
- It does not prescribe medicines or dosages.
- AI-generated information may be inaccurate or incomplete.
- Users should consult qualified healthcare professionals for personal medical advice.
- In emergencies, users should contact emergency medical services immediately.

**This project is an educational prototype, not a replacement for professional medical care.**

## 🚀 Future Enhancements

- Retrieval-Augmented Generation (RAG) using verified medical documents.
- ChromaDB integration for semantic document search.
- Medical source citations in AI responses.
- Voice input and speech responses.
- Hindi and additional Indian language support.
- Secure user authentication.
- Patient conversation history.
- Admin dashboard for managing medical knowledge documents.
- Improved medical safety and response evaluation.

## 👨‍💻 Author

**Saurabh Girhe**

Third-Year Information Technology Engineering Student

**Skills & Technologies:** Python | FastAPI | Streamlit | Generative AI | Machine Learning

GitHub: [Saurabh Girhe](https://github.com/saurabhgirheit2024-blip)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python and Generative AI.**
