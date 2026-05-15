import json
from app.agents.copywriter import CopywriterAgent
from app.pipeline.base import run_agent


def run_rewrite_pipeline(
    original_text: str,
    copy_type: str = "email",
    business_type: str = "",
    target_audience: str = "",
    tone_preference: str = "",
) -> dict:
    copywriter = CopywriterAgent()
    result = run_agent(copywriter, {
        "original_text": original_text,
        "copy_type": copy_type,
        "business_type": business_type,
        "target_audience": target_audience,
        "tone_preference": tone_preference,
    })

    return {
        "rewrite": result,
        "score": {"total_score": 0, "passed": True, "penalties": []},
    }
