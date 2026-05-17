from app.agents.base import BaseAgent
from app.agents.styles import MASTER_STYLES

CATEGORY_SPECS = {
    "cold_email": {"subject_req": "lowercase, under 35 chars, reads like a text", "sections": ["opening line: specific observation about them — under 10 words", "the pain: their problem in their context with 1 specific number", "the offer: what they get, specific outcome, zero risk — the centerpiece", "the why: one credential, one result — just enough proof", "the ask: under 7 words, low friction"], "output_cta": False, "max_words": 120},
    "follow_up": {"subject_req": "casual reference to previous", "sections": ["reference last email — no apologies", "new value they did not get before — specific insight or data", "offer repeated stronger with added detail", "the ask — even easier than email 1, under 7 words"], "output_cta": False, "max_words": 100},
    "warm_email": {"subject_req": "casual, inside-reference", "sections": ["connection reference — how you know them", "why reaching out now — relevant context", "the offer — feels like doing them a favor, not selling", "the ask — casual, under 7 words"], "output_cta": False, "max_words": 100},
    "sales_letter": {"subject_req": None, "sections": ["HEADLINE (< 80 chars)", "SUBHEADLINE", "OPENING (enter their mind)", "THE PROBLEM", "THE MECHANISM (3 steps)", "THE PROOF", "THE OFFER STACK", "THE CLOSE", "P.S."], "output_cta": True, "max_words": 500},
    "landing_page": {"subject_req": None, "sections": ["HEADLINE", "SUBHEADLINE", "HERO CTA", "PAIN BULLETS", "SOLUTION (3 named steps)", "PROOF", "OBJECTION BURNER", "FINAL CTA + URGENCY"], "output_cta": True, "max_words": 400},
    "ad_copy": {"subject_req": None, "sections": ["HOOK (< 50 chars)", "BODY (5 bullets, 1 line each)", "CTA (< 30 chars)"], "output_cta": True, "max_words": 80},
    "social_post": {"subject_req": None, "sections": ["HOOK", "BODY (story or insight, 200 words)", "CTA (engagement)"], "output_cta": True, "max_words": 250},
    "vsl_script": {"subject_req": None, "sections": ["HOOK (30s)", "PAIN (90s)", "MECHANISM (180s)", "PROOF (300s)", "OFFER (300s)", "CTA x3"], "output_cta": True, "max_words": 1000},
    "sms_outreach": {"subject_req": None, "sections": ["FIRST LINE (specific)", "OFFER (1 sentence)", "ASK (under 5 words)"], "output_cta": False, "max_words": 30},
    "voicemail": {"subject_req": None, "sections": ["WHO YOU ARE (5s)", "WHY CALLING (10s)", "WHAT THEY GET (10s)", "CALL BACK NUMBER x2"], "output_cta": False, "max_words": 60},
    "linkedin_dm": {"subject_req": None, "sections": ["SPECIFIC OBSERVATION", "SOMETHING USEFUL (1 insight)", "LOW-FRICTION ASK"], "output_cta": False, "max_words": 60},
    "proposal": {"subject_req": None, "sections": ["EXECUTIVE SUMMARY", "THE PROBLEM", "THE SOLUTION", "INVESTMENT + TERMS", "GUARANTEE", "NEXT STEP"], "output_cta": True, "max_words": 400},
    "demo_script": {"subject_req": None, "sections": ["SETUP (2 min)", "DISCOVERY (8 min, 4 questions)", "DEMO (15 min, tailored)", "CLOSE (5 min, scale + next step)"], "output_cta": False, "max_words": 600},
}

INDUSTRY_FRAMEWORKS = {
    "Solar / Energy": "FOR SOLAR: Lead with ROI math. Every number = money saved. Use: electric bill amount, kWh, PG&E/utility name, roof direction, rebates, net metering. The offer MUST include specific dollar savings. Objection to handle: upfront cost.",
    "SaaS / Tech": "FOR SAAS: Lead with efficiency or revenue gain. Use: MRR, churn %, user count, integration time, ROI timeline. Objection to handle: switching cost.",
    "Real Estate": "FOR REAL ESTATE: Lead with commission or time saved. Use: deal volume, days on market, commission %, lead conversion. Objection to handle: market timing.",
    "E-commerce / D2C": "FOR E-COMMERCE: Lead with AOV or conversion rate. Use: AOV, LTV, CAC, conversion %, cart abandonment. Objection to handle: platform risk.",
    "B2B Services": "FOR B2B: Lead with revenue or efficiency. Use: deal size, pipeline value, close rate, hours saved per week. Objection to handle: integration complexity.",
    "Finance / Insurance": "FOR FINANCE: Lead with security or savings. Use: premium amount, coverage gap, tax savings, protection level. Objection to handle: trust.",
    "Health / Wellness": "FOR HEALTH: Lead with transformation or prevention. Use: time to results, before/after metrics, energy level, pain reduction. Objection to handle: does it work.",
    "Coaching / Consulting": "FOR COACHING: Lead with identity shift. Use: income increase, time freedom, client results, growth rate. Objection to handle: can I do it.",
    "Agency / Marketing": "FOR AGENCY: Lead with ROI from marketing spend. Use: ROAS, lead cost, conversion %, campaign results. Objection to handle: past agency failures.",
    "Education / Info": "FOR EDUCATION: Lead with career or income outcome. Use: salary increase, job placement rate, skill acquisition time. Objection to handle: time commitment.",
    "Local Services": "FOR LOCAL: Lead with convenience or cost savings. Use: time saved, money saved, quality difference, local reputation. Objection to handle: price comparison.",
    "Medical / Dental": "FOR MEDICAL: Lead with outcome or relief. Use: recovery time, success rate, patient stories, insurance coverage. Objection to handle: fear of procedure.",
    "Legal": "FOR LEGAL: Lead with protection or resolution. Use: case value, settlement time, risk exposure, success rate. Objection to handle: legal fees.",
    "Solar / Energy": "FOR SOLAR: Lead with savings math. Every line ties back to dollars saved on their utility bill. Use specific utility names, rate hikes, kWh costs. Objection to handle: upfront cost.",
    "Other": "Be specific to the industry mentioned in the context above.",
    "": "Be specific to the industry mentioned in the context above.",
}


class UnifiedCopyAgent(BaseAgent):
    name = "unified_copy"

    def __init__(self, style_key: str = "hormozi"):
        self.style_key = style_key
        style = MASTER_STYLES.get(style_key, MASTER_STYLES["hormozi"])
        super().__init__()
        self._system_prompt = style["system_prompt"]

    @property
    def system_prompt(self):
        return self._system_prompt

    @system_prompt.setter
    def system_prompt(self, value):
        self._system_prompt = value

    def run(self, input_data: dict) -> dict:
        category = input_data.get("category", "cold_email")
        offer = input_data.get("offer", "")
        audience = input_data.get("audience", "")
        industry = input_data.get("industry", "")
        pain = input_data.get("pain_points", "")
        outcome = input_data.get("desired_outcome", "")
        benefits = input_data.get("key_benefits", "")
        diff = input_data.get("differentiation", "")
        price = input_data.get("price", "")
        personalization = input_data.get("personalization", False)
        recipient_info = input_data.get("recipient_info", "")
        extra_context = input_data.get("extra_context", "")
        hyper_mode = input_data.get("hyper_mode", False)
        prompt_mode = input_data.get("prompt_mode", False)
        custom_prompt = input_data.get("custom_prompt", "")
        feedback = input_data.get("feedback", "")

        spec = CATEGORY_SPECS.get(category, CATEGORY_SPECS["cold_email"])
        style = MASTER_STYLES.get(self.style_key, MASTER_STYLES["hormozi"])
        framework = INDUSTRY_FRAMEWORKS.get(industry, INDUSTRY_FRAMEWORKS["Other"])

        sections_list = "\n".join(f"  {i+1}. {s}" for i, s in enumerate(spec["sections"]))

        pers_rule = ""
        if personalization and recipient_info:
            pers_rule = f"USE THESE REAL VALUES IN THE COPY: {recipient_info}. Substitute them directly into the greeting and body. Do NOT leave {{ }} placeholders."
        else:
            pers_rule = "No personalization data provided. Use a generic one-word greeting (like the industry or role) or no greeting at all. NEVER use {{ }} template tags."

        hyper_rule = ""
        if hyper_mode and extra_context:
            hyper_rule = f"HYPER MODE: The EXTRA section contains scraped data from their actual website. You MUST open with a reference to an actual page element from that data — a real headline, CTA text, or section name. NOT generic."

        extra_block = f"\nEXTRA DATA (scraped website or additional context):\n{extra_context}\n" if extra_context else ""

        context_data = f"""INDUSTRY: {industry or 'Not specified'}
OFFER: {offer or 'Not specified'}
AUDIENCE: {audience or 'Not specified'}
PAIN: {pain or 'Not specified'}
DESIRED OUTCOME: {outcome or 'Not specified'}
BENEFITS: {benefits or 'Not specified'}
DIFFERENTIATION: {diff or 'Not specified'}
PRICE: {price or 'Not specified'}
{extra_block}"""

        if prompt_mode and custom_prompt.strip():
            user_prompt = f"""YOU MUST WRITE THIS COPY USING THE EXACT STRUCTURE BELOW. DO NOT DEVIATE.

USER REQUEST: {custom_prompt}

{context_data}

YOUR COPY MUST FOLLOW THESE SECTIONS IN ORDER (as internal structure — do NOT output labels):
{sections_list}

CRITICAL: The sections above are your STRUCTURE. Do NOT include section labels or numbers in the output. Do not write "1. PERSONAL OBSERVATION" or "THE PAIN" or any section headers. Write clean, flowing copy a human would send — just the actual email text, no labels, no bold headers, just prose.

RULES (YOU CANNOT BREAK THESE):
1. {framework}
2. {pers_rule}
3. {hyper_rule if hyper_rule else 'If the offer mentions specific benefits or numbers, use those exact numbers in the copy.'}
4. NEVER use: unlock, game-changer, revolutionize, leverage, delve, synergy, ecosystem, tapestry, cutting-edge.
5. NEVER use generic adjectives (outdated, modern, beautiful). Be specific.
6. Every paragraph earns its place or gets deleted. No fluff.
7. DO NOT output section labels or numbers in the copy body. Just the actual email text.

Write as {style['name']}. Use their voice, their rules, their signature moves.

Return JSON:
{{"headline_or_subject": "string", "body": "full copy following the numbered sections above", "cta": "only if this category requires a separate CTA", "framework_used": "which techniques applied", "why_this_works": "1 sentence"}}
Output ONLY valid JSON."""
        else:
            user_prompt = f"""YOU MUST WRITE THIS COPY USING THE EXACT STRUCTURE BELOW. DO NOT DEVIATE.

{context_data}

WRITE A {category.replace('_', ' ').upper()} WITH THESE SECTIONS IN ORDER (as internal structure — do NOT output labels):
{sections_list}

CRITICAL: The sections above are your STRUCTURE. Do NOT include section labels or numbers in the output. Do not write "1. PERSONAL OBSERVATION" or "THE PAIN" or any section headers. Write clean, flowing copy a human would send — just the actual text, no labels, no bold headers, just prose.

RULES (YOU CANNOT BREAK THESE):
1. {framework}
2. {pers_rule}
3. {hyper_rule if hyper_rule else 'Use the numbers from the context data above. If the context mentions save $2400/yr, use $2400/yr. Do NOT invent new numbers.'}
4. NEVER use: unlock, game-changer, revolutionize, leverage, delve, synergy, ecosystem, tapestry, cutting-edge, best-in-class, world-class.
5. NEVER use generic adjectives without specific evidence.
6. Every sentence fights for its life. Delete anything that does not earn its place.
7. DO NOT output section labels or numbers in the copy body. Just the actual copy.

{f'FEEDBACK FROM PREVIOUS FAILED ATTEMPT. FIX ALL OF THESE: {feedback}' if feedback else ''}

Write as {style['name']}. Use their voice.

Return JSON:
{{"headline_or_subject": "string", "body": "full copy following the numbered sections above", "cta": "{'required' if spec['output_cta'] else 'leave empty string — CTA is in body'}", "framework_used": "which techniques", "why_this_works": "1 sentence"}}
Output ONLY valid JSON."""

        rag_query = f"{category} {industry} copywriting framework template {self.style_key}"
        return {"user_prompt": user_prompt, "rag_query": rag_query, "category": category}
