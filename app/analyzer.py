"""Explainable keyword-based resume analysis."""
import re
from collections import Counter

STOP_WORDS = {"and","the","for","with","that","this","from","you","your","are","was","will","have","has","had","our","their","they","about","into","over","under","using","use","used","who","what","when","where","how","can","able","ability","work","working","years","year","experience","required","preferred","strong","good","excellent","knowledge","skills","skill","developer","engineer","candidate","role","position"}

def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z0-9+#.\\-]{1,}", text.lower())

def extract_keywords(job_description: str, limit: int = 40) -> list[str]:
    tokens = [t for t in tokenize(job_description) if t not in STOP_WORDS and len(t) > 2]
    return [word for word, _ in Counter(tokens).most_common(limit)]

def analyze_resume(resume_text: str, job_description: str) -> dict:
    if not resume_text.strip() or not job_description.strip():
        raise ValueError("Resume text and job description are both required.")
    keywords = extract_keywords(job_description)
    resume_tokens = set(tokenize(resume_text))
    matched = [word for word in keywords if word in resume_tokens]
    missing = [word for word in keywords if word not in resume_tokens]
    score = round(len(matched) / len(keywords) * 100) if keywords else 0
    return {"score": score, "matched_keywords": matched, "missing_keywords": missing,
            "total_keywords": len(keywords),
            "summary": f"Found {len(matched)} of {len(keywords)} selected job-description keywords.",
            "disclaimer": "This is a simple wording match, not a measure of candidate quality or a hiring recommendation."}
