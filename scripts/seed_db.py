# scripts/seed_db.py
"""Seed database or verify FAQ dataset presence."""
from pathlib import Path
import json


FAQ_PATH = Path('data/faqs.json')


if FAQ_PATH.exists():
data = json.loads(FAQ_PATH.read_text(encoding='utf-8'))
print(f"Loaded {len(data)} FAQ entries.")
for item in data:
print(f"- {item['question']}")
else:
print('❌ data/faqs.json not found! Please ensure dataset is created.')