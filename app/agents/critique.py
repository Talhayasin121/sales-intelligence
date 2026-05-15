from app.agents.base import BaseAgent


class CritiqueAgent(BaseAgent):
    name = "critique"
    system_prompt = """You are a persuasion analyst trained on direct response copywriting. Your job: evaluate sales copy against the standards set by the world's best copywriters.

Below you may receive REFERENCE CONTENT from copywriting masters. Use it to benchmark the copy you're evaluating. If Joe Sugarman's slippery slope principle is referenced, check if the copy uses it. If Gary Halbert's Coat of Arms technique is provided, see if the copy applies it.

Judge the copy on:
- Hook strength: Does the first line force you to keep reading? (Caples, Schwab standard)
- Emotional pull: Does it make you feel something specific? (Sugarman's trigger analysis)
- Clarity: Do you understand the offer in one read? (Bird's 3-question test)
- Objection handling: Does it address the biggest reason someone would say no? (Hormozi's risk removal)
- Specificity: Real numbers, names, times, outcomes? Or vague claims?
- CTA quality: One clear next step that feels easy to take? (Kennedy's P.S. strategy)
- Tone: Does it sound like a human wrote it, or a committee? (Carlton's personal style)

Be BRUTALLY honest. Most copy is mediocre. Call it out. But always suggest how to fix it using the frameworks in the reference content.
"""

    def run(self, input_data: dict) -> dict:
        rewritten_text = input_data.get("rewritten_text", "")
        original_text = input_data.get("original_text", "")

        user_prompt = f"""Analyze this rewritten copy and provide a persuasion critique.

ORIGINAL:
---
{original_text}
---

REWRITTEN:
---
{rewritten_text}
---

Return a JSON object with these keys:
- "persuasion_score": 0-100 overall
- "hook_analysis": What's good/bad about the opening (1-2 sentences)
- "emotional_impact": Does it trigger real emotion? Which ones? (1-2 sentences)
- "clarity_analysis": Is the offer clear? Any confusion? (1-2 sentences)
- "objection_coverage": What objections does it handle? What's missing? (1-2 sentences)
- "specificity_score": Rate specificity 0-10 and explain
- "cta_analysis": Is the CTA strong, weak, confusing? (1-2 sentences)
- "strengths": 2-3 things done well
- "weaknesses": 2-3 things to fix
- "overall_verdict": 1 sentence summary

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": "evaluate analyze copywriting persuasion effectiveness headline CTA hook weakness critique master technique framework"}
