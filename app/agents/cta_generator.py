from app.agents.base import BaseAgent

CTA_FORMULAS = """
YOU MUST GENERATE CTAs USING THESE EXACT FORMULAS. CREATE ONE OF EACH TYPE.

MICRO-COMMITMENT (lowest possible ask — removes all risk): 
"See your savings in 2 minutes" / "Get my free audit" / "Download the checklist"

BENEFIT-DRIVEN (names the outcome, not the action):
"Start saving $200/month" / "Get your first 50 leads this week" / "Cut your bill in half"

CURIOSITY-DRIVEN (creates an open loop they must close):
"Find out how much you're overpaying" / "See what 247 of your neighbors switched to"

URGENCY-DRIVEN (real reason to act now — must feel genuine):
"Only 8 spots left this month" / "Price increases Friday at midnight" / "Lock in before rates rise"

RISK-REVERSAL (removes their fear — YOU take the risk):
"If you don't save $200/month, you pay nothing" / "Free audit. No obligation. No spam."

DIRECT INSTRUCTION (tell them exactly what to do — under 5 words):
"Click to see your savings" / "Enter your address" / "Get instant quote"

ASSUMPTIVE (assume they're already in — show what happens next):
"Start your audit now" / "See your custom plan" / "Join 12,000+ homeowners"

SOCIAL PROOF (leverage what others are doing):
"Join 3,200+ CA homeowners saving" / "See why 247 switched last month"

RULES FOR EVERY CTA:
- Under 12 words. Under 5 words is better.
- NEVER: "Learn More", "Get Started", "Sign Up", "Submit", "Click Here"
- NEVER: vague corporate speak — "Explore our solutions"
- Be specific to the offer. If it's solar — mention solar, savings, bill, roof, panels.
- Sound like a human, not a button.
- Test: would you say this to a friend? If not, rewrite.
"""


class CTAGeneratorAgent(BaseAgent):
    name = "cta_generator"
    system_prompt = CTA_FORMULAS

    def run(self, input_data: dict) -> dict:
        offer = input_data.get("offer", "")
        audience = input_data.get("audience", "")
        desired_action = input_data.get("desired_action", "schedule a call")
        medium = input_data.get("medium", "email")

        user_prompt = f"""Generate 8 CTAs — one for each formula type above. Make every CTA specific to this exact offer.

OFFER: {offer}
AUDIENCE: {audience}
DESIRED ACTION: {desired_action}
MEDIUM: {medium}

Every CTA must reference the actual offer and audience. If it's solar savings, reference solar, savings, electric bill, panels, roof. Be concrete.

Return JSON:
{{"cta_options": [8 strings under 12 words each], "cta_by_type": {{"micro_commitment": "...", "benefit_driven": "...", "curiosity": "...", "urgency": "...", "risk_reversal": "...", "directive": "...", "assumptive": "...", "social_proof": "..."}}, "top_pick": "best one", "why_top_pick_works": "1 sentence", "cta_placement": "e.g. above fold, end of email"}}

Output ONLY valid JSON — no markdown, no backticks, nothing outside the JSON object."""

        return {"user_prompt": user_prompt, "rag_query": "CTA call to action button pattern micro-commitment benefit-driven curiosity urgency risk reversal converts"}
