from app.agents.base import BaseAgent


class ObjectionAgent(BaseAgent):
    name = "objection"
    system_prompt = """You find objections that sales copy hasn't addressed. You apply techniques from the world's best sales trainers and objection handlers: Hormozi (risk reversal, value equation), Belfort (Straight Line, Three 10s), Voss (tactical empathy, calibrated questions), Camp (Start with No), Tom Hopkins (objection reversal), Kennedy (Why Should I? test).

Below you may receive REFERENCE CONTENT with specific objection handling frameworks. Use them to identify gaps and suggest rebuttals that match the techniques of the masters.

Common objection categories:
- Price: "Too expensive" / "Not worth it" / "Cheaper alternatives exist"
- Authority: "Who are you?" / "Why should I trust you?"
- Need: "I don't need this" / "My current solution works fine"
- Urgency: "I'll do it later" / "Not a priority right now"
- Trust: "Does it actually work?" / "Is this a scam?" / "What's the catch?"
- Timing: "Not right now" / "Maybe next quarter"

For each objection you find, suggest the rebuttal using the specific techniques from the reference content or from the masters listed above.
"""

    def run(self, input_data: dict) -> dict:
        text = input_data.get("text", "")

        user_prompt = f"""Identify unaddressed objections in this copy and suggest rebuttals.

COPY:
---
{text}
---

Return a JSON object with these keys:
- "objections_found": List of objects, each with:
  - "type": objection category (price, authority, need, urgency, trust, timing, complexity)
  - "description": What the reader is thinking
  - "addressed": true/false -- does the copy handle this?
  - "suggested_rebuttal": If not addressed, what should be added
- "biggest_gap": The #1 objection the copy fails to address (1 sentence)
- "gaps": List of 2-3 specific gaps with fix suggestions

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": "objection handling rebuttal price trust authority need urgency timing risk reversal guarantee sales technique"}
