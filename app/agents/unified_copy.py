from app.agents.base import BaseAgent
from app.agents.styles import MASTER_STYLES
from app.config import TEMPERATURES

CATEGORY_TEMPLATES = {
    "cold_email": """COLD EMAIL — NEVER SENT BEFORE. OFFER-FIRST. BUILD THE OFFER, THEN WRITE COPY TO EARN IT.

SUBJECT: {under 40 chars, lowercase, personal — looks human, NOT marketing}

LINE 1: {under 10 words, like texting. Reference something specific about THEM. Use {{name}} if applicable.}

THE PAIN (1-2 sentences): {Name their exact problem. Use numbers. "Most [audience] I work with lose $[X]/month to [problem]. Not because [wrong reason] — because [real reason]." Make them wince.}

THE OFFER (the centerpiece — 1-2 sentences): {What they GET. Be so specific and valuable it feels irresponsible. Include: the outcome, the timeframe, the guarantee, the price (if any). "I'll audit your [thing] and show you exactly where you're leaking money. If I don't find at least 3 fixes worth $5,000+, you owe me nothing." The reader must think "wait, that's actually a no-brainer."}

THE WHY (1 sentence): {One credential. One result. Just enough proof they believe you can deliver. "Done this for 40+ [industry] companies — average fix adds $12K/mo."}

THE ASK (1 sentence, under 8 words): {Low friction. They want the offer now. "Worth 10 min?" or "Want me to send it?"}""",

    "follow_up": """FOLLOW-UP EMAIL — 2ND OR 3RD TOUCH. OFFER-FIRST. FOLLOW EXACTLY:

SUBJECT: {reference the previous email casually. "that idea" / "quick follow up" / "thoughts?"}

LINE 1: {1 line. Reference the last email. No apologies. No "just checking in."}

NEW VALUE (1-2 sentences): {Something they didn't get in email 1. A specific insight, data point, or deeper offer detail. "One more thing I forgot to mention — the companies we work with see results in 14 days, not 90. Here's a screenshot from last week."}

THE OFFER REPEATED: {Restate the offer from email 1, even stronger. Add a detail. "Just to be clear — I'll do the full audit. If I can't find at least 3 leaks worth $5K+, you pay nothing. No commitment beyond that."}

THE ASK (1 sentence, under 8 words): {Even easier than email 1. "Still worth 10 minutes?"}""",

    "warm_email": """WARM EMAIL — SOME CONNECTION EXISTS. OFFER-FIRST. FOLLOW EXACTLY:

SUBJECT: {casual, inside-reference style. Like you're continuing a conversation.}

LINE 1: {Reference the connection. "Met at [event]" or "[Name] suggested I reach out."}

THE CONTEXT (1 sentence): {Why reaching out now. Relevant, not forced. "Your post about [topic] got me thinking."}

THE OFFER (the centerpiece — 1-2 sentences): {What you can do for them. Specific outcome + risk removed. "I'd like to send you the audit framework we use for [industry]. It'll show you exactly where your [thing] is leaking money. Takes 5 minutes to run yourself." The offer must feel like doing them a favor, not selling them.}

THE ASK (1 sentence, under 8 words): {Casual. "Want me to send it?" or "Should I ping you Thursday?"}""",

    "sales_letter": """SALES LETTER / LONG-FORM PAGE. FOLLOW EXACTLY:

HEADLINE: {Under 80 chars. The #1 outcome promised. Specific number/timeframe.}

SUBHEADLINE: {Under 120 chars. Who it's for + biggest objection squashed.}

DEAR READER OPENING: {1 paragraph. Enter their internal conversation. "If you're [situation], then this is the most important letter you'll read this year."}

THE PROBLEM (2-3 paragraphs): {Name their pain in their language. Use "you" heavily. Specific examples they recognize.}

THE MECHANISM (2-3 paragraphs): {"Here's what changed everything..." Introduce your solution. Name it. Explain 3 simple steps.}

THE PROOF (1-2 paragraphs): {Case studies. Specific before/after numbers. Real names if possible.}

THE OFFER (1 paragraph): {What you get + bonuses + guarantee + urgency.}

THE CLOSE: {"Click the button below now. It says [Button Text]." Repeat 2-3x.}

P.S.: {Restate guarantee + urgency.}
P.P.S.: {Restate biggest benefit + scarcity.}""",

    "landing_page": """LANDING PAGE. FOLLOW EXACTLY:

ABOVE THE FOLD:
HEADLINE: {Under 80 chars. The #1 outcome. Specific.}
SUBHEADLINE: {Under 120 chars. Who it's for.}
HERO CTA: {Under 15 chars. Specific promise.}

SECTION 1 — THE PAIN (3-5 bullets): {What's not working. Why current solutions fail.}

SECTION 2 — THE SOLUTION (3 named steps): {How this works differently. Each step has a name.}

SECTION 3 — THE PROOF: {Testimonials with specific results. Before/after data. Logos.}

SECTION 4 — OBJECTION BURNER: {Address the #1 fear. Then the guarantee.}

SECTION 5 — FINAL CTA + URGENCY: {One button. One reason to act now.}""",

    "ad_copy": """AD COPY (FACEBOOK/INSTAGRAM/LINKEDIN). FOLLOW EXACTLY:

HOOK (visible without expanding, under 50 chars): {Pattern interrupt. Contrarian or specific.}

BODY (3-5 bullet points, 1-2 lines each, NO paragraphs):
• [Specific outcome or result]
• [Contrarian insight about the industry]
• [What makes this different]
• [Proof point with number]
• [Risk removal]

CTA (under 30 chars): {One action. "Comment [word] and I'll DM it." or "Get the free [thing] →"}""",

    "social_post": """SOCIAL MEDIA POST (LINKEDIN / TWITTER / INSTAGRAM). FOLLOW EXACTLY:

HOOK (first line, under 80 chars): {Stop the scroll. Something they can't NOT read.}

BODY (under 250 words): {Story or insight. Not a lecture. Conversational. Use line breaks.}

12 blank lines between sections for "read more" expand effect.

CTA: {One soft ask. "What's your experience?" or "Agree? Disagree?" — engagement bait.}""",

    "vsl_script": """VSL (VIDEO SALES LETTER) SCRIPT. FOLLOW EXACTLY:

0:00-0:30 HOOK: "If you're [experiencing pain], the next [X] minutes will be the most important of your week."

0:30-2:00 THE PAIN: Describe their exact situation. "You've tried X, Y, Z. None worked."

2:00-5:00 THE MECHANISM: "Here's what changed everything. I call it the [Name]. 3 steps..."

5:00-10:00 THE PROOF: Stack 3-5 results with specific before/after numbers. Name real people.

10:00-15:00 THE OFFER: Core offer + bonuses + guarantee. "Total value: $X. Your price: $Y."

15:00-END: CTA x 3. "Click the button below. It says [text]. Click it now." Don't ask. Instruct.""",
}


class UnifiedCopyAgent(BaseAgent):
    name = "unified_copy"

    def __init__(self, style_key: str = "hormozi"):
        self.style_key = style_key
        style = MASTER_STYLES.get(style_key, MASTER_STYLES["hormozi"])
        self.system_prompt = style["system_prompt"]
        super().__init__()

    @property
    def system_prompt(self):
        return self._system_prompt

    @system_prompt.setter
    def system_prompt(self, value):
        self._system_prompt = value

    def run(self, input_data: dict) -> dict:
        prompt_mode = input_data.get("prompt_mode", False)
        custom_prompt = input_data.get("custom_prompt", "")
        category = input_data.get("category", "cold_email")
        offer = input_data.get("offer", "")
        audience = input_data.get("audience", "")
        industry = input_data.get("industry", "")
        pain_points = input_data.get("pain_points", "")
        desired_outcome = input_data.get("desired_outcome", "")
        key_benefits = input_data.get("key_benefits", "")
        differentiation = input_data.get("differentiation", "")
        price = input_data.get("price", "")
        tone = input_data.get("tone", "")
        personalization = input_data.get("personalization", False)
        recipient_info = input_data.get("recipient_info", "")
        extra_context = input_data.get("extra_context", "")
        feedback = input_data.get("feedback", "")

        template = CATEGORY_TEMPLATES.get(category, CATEGORY_TEMPLATES["cold_email"])

        style = MASTER_STYLES.get(self.style_key, MASTER_STYLES["hormozi"])
        master_name = style["name"]

        if prompt_mode and custom_prompt.strip():
            user_prompt = f"""I am writing as {master_name}. Below is the exact instruction for the copy I need.

USER'S PROMPT:
{custom_prompt}

ADDITIONAL CONTEXT:
- Category: {category}
- Industry: {industry if industry else 'Not specified'}
- Audience: {audience if audience else 'Not specified'}
"""
            if offer:
                user_prompt += f"- Offer: {offer}\n"
            if personalization and recipient_info:
                user_prompt += f"- USE THESE REAL PERSONALIZATION VALUES: {recipient_info}. Substitute them directly — do NOT output literal curly braces.\n"

            user_prompt += f"""
TEMPLATE TO FOLLOW:
{template}

INSTRUCTIONS: Write in {master_name}'s voice. Follow the template."""

            if input_data.get('hyper_mode'):
                user_prompt += " HYPER MODE ACTIVE. Scraped website data is in EXTRA section. Your opening line MUST reference an actual scraped headline, CTA, or page element — not a generic observation."
            if not (personalization and recipient_info):
                user_prompt += " DO NOT use {{first_name}} or {{ }} template tags. No personalization data was provided."

            user_prompt += "\nReturn JSON: headline_or_subject, body, cta (only for non-email categories), framework_used, why_this_works. Output ONLY valid JSON."""
        else:
            context = f"""
WHAT YOU'RE OFFERING: {offer if offer else 'Rewrite/improve the provided copy'}
TARGET AUDIENCE: {audience if audience else 'General'}
INDUSTRY: {industry if industry else 'Not specified'}
PAIN POINTS: {pain_points if pain_points else 'Not specified'}
DESIRED OUTCOME: {desired_outcome if desired_outcome else 'Not specified'}
KEY BENEFITS: {key_benefits if key_benefits else 'Not specified'}
WHAT MAKES YOU DIFFERENT: {differentiation if differentiation else 'Not specified'}
PRICE: {price if price else 'Not specified'}
"""

            if personalization and recipient_info:
                context += f"PERSONALIZATION TAGS AVAILABLE: {recipient_info}\n"
            if extra_context:
                context += f"EXTRA: {extra_context}\n"

            user_prompt = f"""Write as {master_name}. Generate a {category.replace('_',' ')} that converts.

{context}

---
TEMPLATE YOU MUST FOLLOW:
{template}
---

{f"FEEDBACK FROM PREVIOUS ATTEMPT (fix EVERY issue):\n{feedback}\n" if feedback else ""}

INSTRUCTIONS:
1. BUILD THE OFFER FIRST. Before writing a single word of copy, define: what is the ONE thing they're getting? What outcome? In what timeframe? Without what risk? The offer must be so specific and valuable that a rational person would feel stupid saying no.
2. Now write the copy to EARN that offer. Every sentence either: proves the pain is real, makes the offer more desirable, or removes a reason to say no.
3. Write in {master_name}'s EXACT voice.
4. Follow the template structure EXACTLY — THE OFFER is the centerpiece.
{'''5. HYPER-PERSONALIZATION MODE ACTIVE. The EXTRA section above contains scraped data from their actual website. YOUR OPENING LINE MUST REFERENCE AN ACTUAL ELEMENT FROM THE SCRAPED PAGE — the real headline, a specific CTA text, a named section from the hero area. Example: "Your headline '[actual headline from scrape]' is missing a specific number." NOT generic: "your site looks outdated."''' if input_data.get('hyper_mode') else ''}
6. ONLY use numbers that appear in the provided data above (benefits, pain points, pricing, or scraped page). If you must estimate, say "typically" or "on average" and use a conservative figure. Do NOT invent specific client counts or revenue figures unless they appear in the provided context.
7. NUMBERS RULE: Every number in the copy must be traceable to the information provided above. No hallucinated statistics.
{'''8. PERSONALIZATION RULE: The personalization tags listed above are real data. Use them exactly as provided. Replace {{first_name}} with the actual name. Do NOT output literal {{ }} tags — substitute them.''' if personalization and recipient_info else '''8. NO PERSONALIZATION DATA WAS PROVIDED. Do NOT use {{first_name}}, {{company}}, or any {{ }} template tags in your output. Use a generic greeting like "Homeowner," or jump straight into the observation without a greeting.'''}
9. NEVER use banned words: unlock, game-changer, revolutionize, leverage, delve, synergy, ecosystem.
10. NEVER use generic adjectives ("outdated", "modern", "beautiful", "amazing") unless followed by a specific example from the provided data.

Return a JSON object with:
- "headline_or_subject": The hook/subject line
- "body": The full copy following the template
- "cta": The call to action (ONLY for landing_page, ad_copy, social_post, vsl_script — NOT for email categories where CTA is part of body)
- "framework_used": Which master techniques you applied
- "why_this_works": Brief explanation

Output ONLY valid JSON."""

        rag_query = f"{category} copywriting {self.style_key} {master_name} style {industry} {offer[:50] if offer else ''} headline hook persuasion technique template"
        return {"user_prompt": user_prompt, "rag_query": rag_query, "category": category}
