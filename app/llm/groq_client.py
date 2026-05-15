import time
import json
from openai import OpenAI
from app.config import (
    OPENCODE_API_KEY, OPENCODE_MODEL, OPENCODE_BASE_URL,
    GUARDRAILS,
)

_client = None


def _get_client():
    global _client
    if _client is None:
        _client = OpenAI(
            api_key=OPENCODE_API_KEY or "opencode",
            base_url=OPENCODE_BASE_URL,
        )
    return _client


def _inject_guardrails(system_prompt: str) -> str:
    if GUARDRAILS.strip() not in system_prompt:
        return f"{system_prompt}\n\n{GUARDRAILS}"
    return system_prompt


def _clean_json_response(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        end = None
        for i, line in enumerate(lines):
            if line.startswith("```") and i > 0:
                end = i
                break
        if end:
            text = "\n".join(lines[1:end])
        else:
            text = text.lstrip("`").rstrip("`")
    return text.strip()


def chat(
    system_prompt: str,
    user_prompt: str,
    rag_context: str | None = None,
    temperature: float = 0.7,
    max_retries: int = 2,
) -> str:
    system_prompt = _inject_guardrails(system_prompt)

    if rag_context:
        system_prompt = f"{system_prompt}\n\n## REFERENCE CONTENT:\n{rag_context}"

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    last_error = None
    for attempt in range(max_retries + 1):
        try:
            client = _get_client()
            response = client.chat.completions.create(
                model=OPENCODE_MODEL,
                messages=messages,
                temperature=temperature,
            )
            return response.choices[0].message.content
        except Exception as e:
            last_error = e
            if attempt < max_retries:
                time.sleep(2)
    raise last_error


def chat_json(
    system_prompt: str,
    user_prompt: str,
    rag_context: str | None = None,
    temperature: float = 0.4,
    max_retries: int = 2,
) -> dict:
    json_system = f"{system_prompt}\n\nIMPORTANT: Output ONLY valid JSON. No markdown, no backticks, just the raw JSON object."
    raw = chat(
        system_prompt=json_system,
        user_prompt=user_prompt,
        rag_context=rag_context,
        temperature=temperature,
        max_retries=max_retries,
    )
    text = _clean_json_response(raw)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        raw2 = chat(
            system_prompt=f"{json_system}\n\nCRITICAL: Your previous response was not valid JSON. Output ONLY a valid JSON object this time.",
            user_prompt=f"The JSON you provided was invalid. Original raw output:\n{raw}\n\nPlease output a valid JSON object that matches the schema.",
            temperature=0.1,
            max_retries=1,
        )
        text2 = _clean_json_response(raw2)
        return json.loads(text2)
