# Demo Steps for AI Customer Support Simulator


## 1️⃣ Start the Backend
```bash
uvicorn backend.app.main:app --reload --port 8000


## 2️⃣ Check FAQ data
python scripts/seed_db.py

## 3️⃣ Send test queries
curl -X POST http://localhost:8000/query \
-H 'Content-Type: application/json' \
-d '{"session_id":"demo-1","message":"How do I reset my password?"}'

## 4️⃣ Trigger an escalation
curl -X POST http://localhost:8000/query \
-H 'Content-Type: application/json' \
-d '{"session_id":"demo-1","message":"I need help with an issue not covered in FAQ"}'

## 5️⃣ Retrieve session messages
curl http://localhost:8000/session/demo-1/messages

## 6️⃣ Frontend demo
cd frontend
npm install
npm start

Then open http://localhost:3000 to test the full chat experience.