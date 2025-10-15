# backend/app/llm.py
import os
import json
from typing import Dict, Any
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
ESCALATION_THRESHOLD = float(os.getenv("ESCALATION_THRESHOLD", 0.55))


import openai
openai.api_key = OPENAI_API_KEY


# Synchronous helper (simple) — in production, prefer async client


def generate_response(prompt: str, max_tokens: int = 300) -> Dict[str, Any]:
try:
resp = openai.ChatCompletion.create(
model=OPENAI_MODEL,
messages=[{"role": "user", "content": prompt}],
max_tokens=max_tokens,
temperature=0.2,
)
text = resp.choices[0].message.content.strip()
except Exception as e:
# fallback
text = json.dumps({"answer": "Sorry, I could not reach the LLM.", "confidence": 0.0, "escalate": True, "agent_note": str(e)})


# try parse JSON out of text
try:
parsed = json.loads(text)
except Exception:
# if not JSON, wrap
parsed = {"answer": text, "confidence": 0.6, "escalate": False, "agent_note": ""}
return parsed




def should_escalate_from_confidence(conf: float) -> bool:
return conf < ESCALATION_THRESHOLD