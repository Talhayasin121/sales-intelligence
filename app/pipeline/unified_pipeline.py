import json
from app.agents.unified_copy import UnifiedCopyAgent
from app.pipeline.base import run_agent


def run_unified_pipeline(
    style: str = "hormozi",
    category: str = "cold_email",
    prompt_mode: bool = False,
    custom_prompt: str = "",
    offer: str = "",
    audience: str = "",
    industry: str = "",
    pain_points: str = "",
    desired_outcome: str = "",
    key_benefits: str = "",
    differentiation: str = "",
    price: str = "",
    personalization: bool = False,
    recipient_info: str = "",
    extra_context: str = "",
    hyper_mode: bool = False,
) -> dict:
    agent = UnifiedCopyAgent(style_key=style)
    input_data = {
        "prompt_mode": prompt_mode,
        "custom_prompt": custom_prompt,
        "category": category,
        "offer": offer,
        "audience": audience,
        "industry": industry,
        "pain_points": pain_points,
        "desired_outcome": desired_outcome,
        "key_benefits": key_benefits,
        "differentiation": differentiation,
        "price": price,
        "personalization": personalization,
        "recipient_info": recipient_info,
        "extra_context": extra_context,
        "hyper_mode": hyper_mode,
    }
    result = run_agent(agent, input_data)
    return {
        "rewrite": result,
        "score": {"total_score": 0, "passed": True, "penalties": [], "dimensions": {}},
    }
