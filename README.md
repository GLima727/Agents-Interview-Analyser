# TalkWithMeApp

A minimal FastAPI + Groq LLM + SQLite base template for quickly spinning up AI chat applications.

## Stack

- **Backend**: FastAPI
- **LLM**: Groq API (llama3-8b-8192)
- **Database**: SQLite + SQLAlchemy
- **Frontend**: Vanilla HTML/CSS/JS
- **Container**: Docker

## Project Structure

```
TalkWithMeApp/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── routers/
│   │   └── chat.py          # Chat API endpoints
│   └── services/
│       └── llm.py           # Groq API integration
├── db/
│   ├── database.py          # SQLAlchemy engine, session, init
│   └── models.py            # Database table definitions
├── frontend/
│   ├── index.html           # Main page
│   ├── style.css
│   └── app.js
├── .env                     # Environment variables (not committed)
├── Dockerfile
└── requirements.txt
```

## Getting Started

### 1. Clone and set up environment

```bash
git clone <repo-url>
cd TalkWithMeApp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy the `.env` file and fill in your keys:

```
GROQ_API_KEY=your_groq_api_key_here
DATABASE_URL=sqlite:///./db/app.db
```

Get a free Groq API key at [console.groq.com](https://console.groq.com).

### 3. Run locally

```bash
uvicorn app.main:app --reload
```

App will be available at `http://localhost:8000`.

### 4. Run with Docker

```bash
docker build -t talkwithme .
docker run -p 8000:8000 --env-file .env talkwithme
```

## API Endpoints

| Method | Path    | Description          |
|--------|---------|----------------------|
| GET    | `/`     | Redirects to `/chat` |
| GET    | `/chat` | Serves the chat page |
| POST   | `/chat` | Sends a message to the LLM |

### POST /chat

Request:
```json
{ "content": "Hello!" }
```

Response:
```json
{ "role": "assistant", "content": "Hi! How can I help you?" }
```

## Swapping the LLM Model

Edit `app/services/llm.py` and change the `model` parameter:

```python
completion = client.chat.completions.create(
    model="llama3-8b-8192",  # change this
    ...
)
```

Available Groq models: `llama3-8b-8192`, `llama3-70b-8192`, `mixtral-8x7b-32768`.
