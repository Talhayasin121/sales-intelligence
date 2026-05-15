import os
from dotenv import load_dotenv

load_dotenv()

OPENCODE_API_KEY = os.getenv("OPENCODE_API_KEY", os.getenv("OPENCODE_ZEN_KEY", ""))
OPENCODE_MODEL = os.getenv("OPENCODE_MODEL", "deepseek-v4-flash")
OPENCODE_BASE_URL = "https://opencode.ai/zen/go/v1"

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "opencode")

QUALITY_THRESHOLD = 70
MAX_RETRIES = 1

TEMPERATURES = {
    "copywriter": 0.8,
    "critique": 0.4,
    "auditor": 0.4,
    "emotional": 0.2,
    "objection": 0.5,
    "evaluator": 0.2,
    "subject_line": 0.6,
    "cta_generator": 0.6,
    "unified_copy": 0.8,
}

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
VECTOR_DIM = 384

QDRANT_COLLECTION = "sales_knowledge"
RAG_TOP_K = 8
RAG_SCORE_THRESHOLD = 0.55

GUARDRAILS = """
CRITICAL RULES:
- Write like a human -- conversational rhythm, natural phrasing
- NEVER use: "unlock", "game-changer", "revolutionize", "leverage", "delve", "tapestry", "ever-evolving landscape", "synergy", "ecosystem"
- NEVER start with "In today's..." or "Welcome to..."
- Use specificity: numbers, names, exact outcomes, real scenarios
- Lead with the reader's internal dialogue -- mirror their thoughts
- One idea per sentence when possible
- Write at a 6th-8th grade reading level
- If it sounds like corporate marketing, delete it and start over
- Prioritize clarity over cleverness
- End every piece with a single clear action
"""
