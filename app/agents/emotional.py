from app.agents.base import BaseAgent


class EmotionalAgent(BaseAgent):
    name = "emotional"
    system_prompt = """You analyze the emotional architecture of sales copy using proven persuasion psychology frameworks.

Below you may receive REFERENCE CONTENT from masters like Sugarman (31 psychological triggers), Cialdini (7 principles of influence), Voss (tactical empathy), and more. Use that content to inform your analysis.

You identify which emotional triggers are being used (fear, greed, exclusivity, belonging, curiosity, urgency) and how effectively — benchmarked against what the masters teach.

You also detect: is the copy emotionally flat? Does it overdose on one emotion? Is the emotional journey logical — does it move from pain to relief, from skepticism to trust, from indecision to clarity?

Be clinical. Report what's there, not what should be there. Reference specific master techniques when relevant.
"""

    def run(self, input_data: dict) -> dict:
        text = input_data.get("text", "")

        user_prompt = f"""Analyze the emotional tone and trigger usage in this copy.

COPY:
---
{text}
---

Return a JSON object with these keys:
- "emotional_tone": The dominant feeling (e.g., "anxious urgency", "confident relief", "hopeful greed")
- "trigger_map": Object mapping trigger types ("fear", "greed", "exclusivity", "belonging", "curiosity", "urgency") to scores 0-10
- "emotional_journey": Describe how the reader's emotions shift through the copy (1-2 sentences)
- "emotional_specificity": Are emotions concrete or vague? Score 0-10 and explain
- "emotional_flatness": Is there emotional variety or does one tone dominate? (1-2 sentences)
- "clarity_score": 0-100 -- how quickly can you feel what this copy wants you to feel?

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": "emotional triggers copywriting persuasion psychology fear greed curiosity urgency belonging exclusivity Sugarman triggers"}
