from app.agents.base import BaseAgent

CTA_SYSTEM = """YOU GENERATE CTAs THAT FORCE THE CLICK. NOT "Learn More." NOT "Get Started." CTAs that make people stop scrolling and act.

THE 8 CTA TYPES (generate one of each — do NOT skip any):

TYPE 1 — RESULT-FIRST: Lead with the exact outcome they get. Start with an action verb.
Pattern: "Get [result] in [timeframe]" or "Start [benefit] today"
Examples: "Get my savings report →" / "Start getting leads this week" / "See your custom ROI breakdown"
BAD: "Download the guide" | GOOD: "Get my 5-minute solar savings report"

TYPE 2 — RISK KILLER: Remove every possible objection in the CTA itself.
Pattern: "[Action] — [what removes risk]"
Examples: "Try it free — cancel anytime" / "Get my audit (no obligation, no spam)" / "See your numbers — takes 2 minutes, zero cost"
BAD: "Sign up for free trial" | GOOD: "Start my free audit (no card, no spam, 2 mins)"

TYPE 3 — CURIOSITY HOOK: Make them NEED to know what happens next.
Pattern: "See [intriguing result/question]"
Examples: "See how much you are overpaying" / "Find out if your roof qualifies" / "Check your savings in 30 seconds"
BAD: "Click here to learn more" | GOOD: "Reveal my savings estimate →"

TYPE 4 — URGENCY ANCHOR: Real scarcity or deadline. Must feel authentic.
Pattern: "[Action] — only [number] left" or "[Action] before [deadline]"
Examples: "Lock in my rate (3 spots left)" / "Apply before Friday midnight" / "Claim my spot — 8 remaining this month"
BAD: "Limited time offer" | GOOD: "Join now — enrollment closes Friday at midnight"

TYPE 5 — SOCIAL PROOF: Leverage what others are doing right now.
Pattern: "Join [number]+ [people] who [achieved result]"
Examples: "Join 3,200+ homeowners saving" / "See why 247 switched last month" / "Get the report 12,000+ have requested"
BAD: "Join our community" | GOOD: "See what 247 of your neighbors already did"

TYPE 6 — DIRECT COMMAND: Under 4 words. Tell them exactly what to do. No explanation.
Pattern: "[Action verb] [what]"
Examples: "See my savings" / "Send the report" / "Start my audit" / "Show me how"
BAD: "Submit" | GOOD: "Reveal my savings now"

TYPE 7 — ASSUMPTIVE CLOSE: Act like they have already decided. Show them the next step.
Pattern: "Your [thing] is ready" or "[Action] — takes [time]"
Examples: "Your custom report is ready" / "Start my 2-minute audit" / "View my personalized breakdown"
BAD: "Would you like to continue?" | GOOD: "Open my savings report"

TYPE 8 — VALUE STACK: Name what they get + what it is worth + what it costs.
Pattern: "[Action] — [value] for [price or free]"
Examples: "Get my $197 audit — free today" / "Claim your $500 consultation (no cost)" / "Start my free analysis (usually $97)"
BAD: "Get a free consultation" | GOOD: "Claim my free audit (valued at $197)"

EVERY CTA MUST:
- Start with an action verb: Get, See, Start, Reveal, Claim, Check, Find, Join, Try, Lock
- Be under 10 words. Under 5 words wins more.
- Match the offer exactly. If solar, use words like savings, bill, roof, panels, rate.
- Feel like a human wrote it in 3 seconds. No corporate speak.
- Include an arrow, checkmark, or implied movement when possible: "→" "»"

BANNED WORDS IN CTAs (instant failure if used):
- Learn More, Get Started, Sign Up, Submit, Click Here, Download, Read More
- Explore, Discover (unless paired with a specific result), Book Now, Register

Remember: The best CTA is the natural conclusion of an irresistible offer. If the offer is strong enough, the CTA is just the door they walk through."""


class CTAGeneratorAgent(BaseAgent):
    name = "cta_generator"
    system_prompt = CTA_SYSTEM

    def run(self, input_data: dict) -> dict:
        offer = input_data.get("offer", "")
        audience = input_data.get("audience", "")
        desired_action = input_data.get("desired_action", "schedule a call")
        medium = input_data.get("medium", "email")

        user_prompt = f"""Generate 8 CTAs — one for each of the 8 types above. Every CTA must be specific to this exact offer.

OFFER: {offer}
AUDIENCE: {audience}
DESIRED ACTION: {desired_action}
MEDIUM: {medium}

Make every CTA:
- Specific to the offer and audience
- Start with action verb
- Under 10 words each
- Use industry-specific language from the offer
- Combine the CTA type with the actual offer details

Return JSON:
{{"cta_options": [8 strings], "cta_by_type": {{"result_first": "...", "risk_killer": "...", "curiosity_hook": "...", "urgency_anchor": "...", "social_proof": "...", "direct_command": "...", "assumptive_close": "...", "value_stack": "..."}}, "top_pick": "the single best CTA", "why_top_pick_works": "why it outperforms the others for this specific offer", "cta_placement": "where this CTA converts best"}}

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": "call to action CTA conversion button formula direct command risk reversal urgency proof test winner"}
