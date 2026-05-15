import json
from typing import Any
from app.agents.base import BaseAgent
from app.llm.groq_client import chat, chat_json
from app.rag.qdrant_store import search as rag_search
from app.rag.seeder import seed_knowledge_base
from app.config import QUALITY_THRESHOLD, MAX_RETRIES, TEMPERATURES, RAG_TOP_K, RAG_SCORE_THRESHOLD

_seeded = False


def _ensure_seeded():
    global _seeded
    if not _seeded:
        seed_knowledge_base()
        _seeded = True


def _get_rag_context(rag_query: str) -> str | None:
    if not rag_query:
        return None
    results = rag_search(rag_query, top_k=RAG_TOP_K, score_threshold=RAG_SCORE_THRESHOLD)
    if not results:
        return None
    chunks = []
    for r in results:
        framework = r.get("framework", "")
        emotional = r.get("emotional_trigger", "")
        chunks.append(f"[{framework} | {emotional}]\n{r['text']}")
    return "\n\n---\n".join(chunks)


def _get_temperature(agent_name: str) -> float:
    return TEMPERATURES.get(agent_name, 0.5)


def run_agent(agent: BaseAgent, input_data: dict) -> dict:
    _ensure_seeded()
    agent_input = agent.run(input_data)
    user_prompt = agent_input.get("user_prompt", "")
    rag_query = agent_input.get("rag_query", "")
    rag_context = _get_rag_context(rag_query)
    temperature = _get_temperature(agent.name)
    result = chat_json(
        system_prompt=agent.system_prompt,
        user_prompt=user_prompt,
        rag_context=rag_context,
        temperature=temperature,
    )
    return result


def run_agent_text(agent: BaseAgent, input_data: dict) -> str:
    _ensure_seeded()
    agent_input = agent.run(input_data)
    user_prompt = agent_input.get("user_prompt", "")
    rag_query = agent_input.get("rag_query", "")
    rag_context = _get_rag_context(rag_query)
    temperature = _get_temperature(agent.name)
    return chat(
        system_prompt=agent.system_prompt,
        user_prompt=user_prompt,
        rag_context=rag_context,
        temperature=temperature,
    )


class PipelineRunner:
    def __init__(self, evaluator: BaseAgent | None = None):
        self.evaluator = evaluator

    def run_with_quality_gate(self, generate_fn, evaluate_fn, input_data: dict) -> dict:
        result = generate_fn(input_data)
        if not self.evaluator:
            return result

        for attempt in range(MAX_RETRIES + 1):
            eval_result = evaluate_fn(result)
            total_score = eval_result.get("total_score", 0)

            if total_score >= QUALITY_THRESHOLD:
                result["score"] = eval_result
                result["passed"] = True
                return result

            if attempt < MAX_RETRIES:
                fix_instructions = eval_result.get("fix_instructions", "")
                input_data["feedback"] = fix_instructions
                result = generate_fn(input_data)

        result["score"] = eval_result
        result["passed"] = False
        return result
