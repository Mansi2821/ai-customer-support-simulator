# backend/app/utils.py
import json
from pathlib import Path
from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


_FAQ_PATH = Path(__file__).parent.parent.parent / "data" / "faqs.json"
_FAQS = []
_TFIDF = None
_VECTOR = None




def load_faqs():
global _FAQ_PATH, _FAQS, _TFIDF, _VECTOR
if _FAQ_PATH.exists():
_FAQS = json.loads(_FAQ_PATH.read_text(encoding='utf-8'))
corpus = [q['question'] + ' ' + q.get('answer','') for q in _FAQS]
if corpus:
_TFIDF = TfidfVectorizer().fit(corpus)
_VECTOR = _TFIDF.transform(corpus)




load_faqs()




def retrieve_top_k(user_query: str, k: int = 3) -> List[Dict]:
if _VECTOR is None:
return []
qv = _TFIDF.transform([user_query])
sims = cosine_similarity(qv, _VECTOR)[0]
idxs = sims.argsort()[::-1][:k]
results = []
for i in idxs:
results.append({"faq": _FAQS[i], "score": float(sims[i])})
return results