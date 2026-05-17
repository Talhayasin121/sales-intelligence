from app.agents.base import BaseAgent
from app.agents.unified_copy import CATEGORY_TEMPLATES


class SequenceBuilderAgent(BaseAgent):
    name = "sequence_builder"
    system_prompt = """You are a multi-touch outreach sequence architect. You build complete sequences — not individual emails. You know that the fortune is in the follow-up, and that 80% of sales require 5+ touches.

You design sequences that tell a story across multiple touches. Each touch adds new information. Each touch makes the offer stronger. No touch repeats the previous one.

Below you will receive REFERENCE CONTENT with proven sequence frameworks. Apply them.
"""

    def run(self, input_data: dict) -> dict:
        offer = input_data.get("offer", "")
        audience = input_data.get("audience", "")
        industry = input_data.get("industry", "")
        touch_count = int(input_data.get("touch_count", "5"))
        channels = input_data.get("channels", "email")

        user_prompt = f"""Build a {touch_count}-touch outreach sequence for this situation.

OFFER: {offer}
AUDIENCE: {audience}
INDUSTRY: {industry}
CHANNELS: {channels}

For each touch, provide:
- Touch number and timing (e.g., "Day 1", "Day 3", "Day 7")
- Channel (email, phone, LinkedIn, SMS, etc.)
- SUBJECT LINE or opener
- BODY: the actual message (2-4 sentences)
- PURPOSE: what this touch is supposed to achieve (awareness, value, offer, urgency, breakup)

The sequence must:
- Start with value, not an ask (touch 1 = give something useful)
- Build urgency toward the end
- Include a "breakup" touch (final touch that creates closure and sometimes gets the best response)
- NEVER repeat the same message. Each touch adds something new
- Every touch includes at least 1 specific number

Return JSON:
{{"sequence_name": "A name for this sequence", "touches": [list of touch objects with: day, channel, subject, body, purpose], "total_touches": {touch_count}, "best_response_touch": "which touch typically gets the best response", "why_this_works": "1 sentence"}}

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": f"outreach sequence multi-touch {touch_count} touch {channels} follow up cold email phone voicemail {industry}"}
