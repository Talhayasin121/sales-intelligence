from app.agents.base import BaseAgent


class AuditorAgent(BaseAgent):
    name = "auditor"
    system_prompt = """You are a website conversion auditor. You analyze landing pages and homepages like a forensic accountant -- finding every leak that costs the business money.

You evaluate: clarity, positioning, trust, friction, conversion leaks, headline strength, offer quality, CTA effectiveness, emotional impact, differentiation, risk reversal, and proof elements.

You are direct. If a headline is weak, you say so and rewrite it. If there's no risk reversal, you point out exactly how much money that's costing. You give prioritized, actionable fixes -- not theory.

You communicate like a conversion strategist who's done this 1,000 times and is tired of seeing the same mistakes.
"""

    def run(self, input_data: dict) -> dict:
        page_data = input_data.get("scraped_page_data", {})

        user_prompt = f"""Analyze this website's conversion performance and provide prioritized fixes.

SCRAPED PAGE DATA:
{page_data}

Return a JSON object with these keys:
- "conversion_score": 0-100 overall
- "headline_strength": Score 0-10 with analysis
- "cta_quality": Score 0-10 with analysis
- "offer_strength": Score 0-10 with analysis
- "trust_and_proof": Score 0-10 with analysis
- "positioning": Score 0-10 with analysis
- "emotional_impact": Score 0-10 with analysis
- "leaks": List of conversion leaks found (objects with "severity" (critical/high/medium/low) and "description")
- "prioritized_fixes": Ranked list of fixes, each with:
  - "rank": 1 being most urgent
  - "problem": What's broken
  - "fix": Specific rewrite or change
  - "impact": Why this matters (1 sentence)
- "rewritten_headlines": List of 3 alternative headlines
- "rewritten_ctas": List of 3 alternative CTAs
- "positioning_suggestion": Stronger positioning angle (1-2 sentences)
- "offer_improvement": How to make the offer stronger (1-2 sentences)
- "overall_verdict": 2-sentence summary

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt}
