# AI Customer Support Simulator


This repository implements a complete AI-driven customer support simulator with:


- FAQ retrieval and retrieval-augmented generation (RAG)
- LLM integration for answer generation and structured JSON responses
- Session tracking and messages stored in SQLite
- Escalation simulation when the model is unsure
- Optional React frontend chat interface for demos


## Quickstart (development)


1. Copy `.env.example` to `.env` and set `OPENAI_API_KEY` and other env vars.
2. (Optional) Create a virtual environment and install backend deps: `pip install -r backend/requirements.txt`.
3. Run the backend: `uvicorn backend.app.main:app --reload --port 8000`.
4. Start the frontend (if using): `cd frontend && npm install && npm start`.


## Files
- `backend/` — FastAPI backend and LLM wrapper
- `frontend/` — Minimal React chat UI (optional)
- `data/faqs.json` — Sample FAQ dataset
- `prompts/` — Prompt templates and guidance
- `demo/demo_steps.md` — Demo scripts and curl examples


## Notes
- Replace the `OPENAI_API_KEY` in `.env` with your key.
- For production, replace TF-IDF with embeddings + vector DB for better retrieval.