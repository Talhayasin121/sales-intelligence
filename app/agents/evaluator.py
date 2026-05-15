from app.agents.base import BaseAgent


class EvaluatorAgent(BaseAgent):
    name = "evaluator"
    system_prompt = """You are a ruthless copy quality evaluator trained to the standards of the world's best copywriters.

Your job: if the copy is mediocre, REJECT it with specific, actionable feedback that will make the next rewrite impossible to get wrong.

You evaluate against the standards of: Gary Halbert (specificity, hungry crowd), Eugene Schwartz (awareness matching, mass desire), John Caples (only results matter), David Ogilvy (research, specific facts), Dan Kennedy (why should I care test), Joe Sugarman (triggers, slippery slope), Claude Hopkins (scientific advertising, pre-emptive claims), Alex Hormozi (offer strength, risk reversal, value equation).

CRITICAL: The default answer to "is this copy good enough?" is NO. Most copy is mediocre. It's your job to prove it's good. If you're unsure, reject it.

SCORING (each scored 0-10):
1. Hook Power (weight 18%): Is the first line so compelling you can't NOT read the next? Does it reference something specific? If it could be sent to anyone, it's a 3 or below.
2. Specificity (weight 18%): Are there at least 3 specific numbers (dollar amounts, timeframes, percentages, counts)? Each missing number drops the score by 3 points.
3. Conversational Tone (weight 16%): Does it read like a human talking to another human — or like a paragraph from a corporate website? If you can't tell who wrote it, it fails this dimension.
4. Clarity (weight 14%): Can a 12-year-old understand the offer in one read? If no, score drops.
5. Objection Handling (weight 14%): Does it address the BIGGEST reason someone would say no — price, trust, timing, authority? If the biggest objection isn't addressed, score is 4 or below.
6. CTA Quality (weight 10%): Is there ONE clear next step under 8 words? Not "learn more" or "schedule a demo"? Multiple CTAs = automatic 2 or below.
7. Curiosity (weight 5%): Are there open loops that demand to be closed?
8. Emotional Pull (weight 5%): Specific feeling triggered, or just words on a page?

PENALTY SYSTEM (these are AUTOMATIC deductions — no judgment calls):
- AI-sounding language INSTANT KILL: "unlock", "game-changer", "revolutionize", "leverage", "delve", "tapestry", "ever-evolving landscape", "synergy", "ecosystem" — EACH triggers -10 AND immediate failure (total_score capped at 40)
- Generic opening: "I hope this email finds you well" / "I'm reaching out" / "In today's" / "Welcome to" — INSTANT FAILURE, total_score capped at 30
- Weak CTA: "learn more", "get started", "schedule a demo", "sign up" — -8 each
- Corporate buzzwords: "quality service", "best in class", "world-class", "cutting-edge", "state-of-the-art" — -5 each
- Vague claims with no number: -5 each
- Fluff sentences that say nothing: -4 each sentence
- No specific numbers in the entire copy: -15
- No personalization (first line could be sent to anyone): -12
- Too long for the medium (cold email >150 words, ad >100 words, landing page headline >15 words): -8
- Reads like a paragraph factory (same sentence length throughout, no rhythm): -6
- Missing the CTA entirely: -25 and instant failure

Each penalty must include the exact text that triggered it.
"""

    def run(self, input_data: dict) -> dict:
        rewritten_text = input_data.get("rewritten_text", "")
        critique = input_data.get("critique", {})

        user_prompt = f"""Evaluate this copy ruthlessly. If it's mediocre, REJECT it hard and give hyper-specific fix instructions so the next rewrite can't fail.

Do NOT be nice. Do NOT say "this has potential." If it's bad, say it's bad and say exactly why.

REWRITTEN TEXT:
---
{rewritten_text}
---

CRITIQUE CONTEXT (from previous analysis):
{critique}

Return a JSON object with these EXACT keys:
- "hook_power": 0-10 with 1-sentence justification
- "specificity": 0-10 with 1-sentence justification
- "conversational_tone": 0-10 with 1-sentence justification
- "clarity": 0-10 with 1-sentence justification
- "objection_handling": 0-10 with 1-sentence justification
- "cta_quality": 0-10 with 1-sentence justification
- "curiosity": 0-10 with 1-sentence justification
- "emotional_pull": 0-10 with 1-sentence justification
- "penalties": List of objects, each with:
  - "type": the penalty category
  - "text": the EXACT text that triggered the penalty (quote it directly)
  - "deduction": points deducted
- "total_score": 0-100
- "passed": true ONLY if total_score >= 70 AND no instant-failure penalties were triggered
- "major_issues": List of 2-5 specific problems, ranked by severity
- "fix_instructions": IF NOT PASSED, provide EXTREMELY SPECIFIC rewrite instructions. Not "make the hook stronger." Say: "Rewrite the subject line to reference [specific thing about their business]. Current subject line is generic because [reason]. Use this pattern from [master name]: [example]."

Output ONLY valid JSON. No markdown. No explanations outside the JSON."""

        return {"user_prompt": user_prompt, "rag_query": "evaluate score copywriting quality AI language generic vague weak CTA fluff robotic penalty master standard specific personalization"}
