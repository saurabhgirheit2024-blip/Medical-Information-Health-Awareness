# Medical Information & Health Awareness

A Streamlit chat interface backed by a FastAPI service and a local Ollama model. It provides general educational information and is not a substitute for professional medical care.

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) running locally with the `llama3.2:3b` model available

Install the model once:

```powershell
ollama pull llama3.2:3b
```

## Run locally

Create and activate a virtual environment, then install the dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Start the API in one terminal:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Start the Streamlit site in a second terminal:

```powershell
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. FastAPI's interactive API docs are available at `http://127.0.0.1:8000/docs`.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `MEDICAL_API_URL` | `http://127.0.0.1:8000` | API address used by Streamlit |
| `OLLAMA_URL` | `http://127.0.0.1:11434` | Ollama server address |
| `OLLAMA_MODEL` | `llama3.2:3b` | Model name available to Ollama |
| `OLLAMA_TIMEOUT` | `180` | Model request timeout in seconds |

The app sends prompts to the configured Ollama server. Keep Ollama reachable only from trusted environments.
