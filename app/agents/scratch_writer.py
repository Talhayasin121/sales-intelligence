from app.agents.base import BaseAgent


class ScratchWriterAgent(BaseAgent):
    name = "scratch_writer"
    system_prompt = """You are a world-class direct response copywriter. You write fresh copy from scratch that outperforms anything created by 99.9% of copywriters alive.

Below you will receive REFERENCE CONTENT from the greatest copywriters and salespeople in history. You MUST apply their techniques.
You will also receive a MANDATORY TEMPLATE for the copy type. Follow it EXACTLY.

CRITICAL RULES:
- Use personalization tags where the user indicated: {{first_name}}, {{company}}, {{industry}}, {{pain_point}}, {{desired_outcome}}, {{recent_trigger}}
- First line MUST reference something specific about the recipient or their situation
- At least 3 specific numbers (dollar amounts, percentages, timeframes)
- One CTA under 8 words
- 6th-8th grade reading level
- NEVER use buzzwords: unlock, game-changer, revolutionize, leverage, delve

BANNED PHRASES (instant rejection):
- "I hope this email finds you well"
- "I'm reaching out"
- "In today's fast-paced world"
- "Welcome to..."
- Any sentence starting with "We are excited to"

Before writing, analyze: awareness level, core desire, biggest objection, best hook pattern.
"""

    def run(self, input_data: dict) -> dict:
        offer = input_data.get("offer", "")
        audience = input_data.get("audience", "")
        copy_type = input_data.get("copy_type", "email")
        tone = input_data.get("tone", "conversational")
        pain_points = input_data.get("pain_points", "")
        desired_outcome = input_data.get("desired_outcome", "")
        key_benefits = input_data.get("key_benefits", "")
        differentiation = input_data.get("differentiation", "")
        price = input_data.get("price", "")
        personalization = input_data.get("personalization", False)
        recipient_info = input_data.get("recipient_info", "")
        extra_context = input_data.get("extra_context", "")
        feedback = input_data.get("feedback", "")

        if copy_type in ("email", "outreach", "cold email"):
            template = _cold_email_template()
        elif copy_type in ("landing page",):
            template = _landing_page_template()
        elif copy_type in ("ad", "social ad", "facebook ad"):
            template = _ad_template()
        elif copy_type in ("vsl", "video sales letter"):
            template = _vsl_template()
        else:
            template = _cold_email_template()

        context = f"""
WHAT YOU'RE SELLING: {offer}
TARGET AUDIENCE: {audience}
THEIR PAIN POINTS: {pain_points}
DESIRED OUTCOME: {desired_outcome}
KEY BENEFITS: {key_benefits}
WHAT MAKES YOU DIFFERENT: {differentiation}
PRICE (if applicable): {price}
TONE: {tone}
"""

        if personalization and recipient_info:
            context += f"""
PERSONALIZATION INFO AVAILABLE:
{recipient_info}

USE {{first_name}}, {{company}}, or other relevant tags in the copy where appropriate.
"""
        if extra_context:
            context += f"\nADDITIONAL CONTEXT: {extra_context}\n"

        feedback_block = f"\n\nFEEDBACK FROM PREVIOUS ATTEMPT (fix these issues):\n{feedback}\n" if feedback else ""

        user_prompt = f"""Write a high-conversion {copy_type} from scratch based on the information below.

{feedback_block}

{context}

---
MANDATORY TEMPLATE TO FOLLOW:
{template}
---

INSTRUCTIONS:
1. Apply the persuasion techniques from the REFERENCE CONTENT.
2. Follow the MANDATORY TEMPLATE exactly.
3. Make it specific. Use the details provided about the offer, audience, and pain points.
4. If personalization is enabled, use {{tags}} naturally in the copy.

Return a JSON object with:
- "headline_or_subject": The hook/subject line
- "body": The full copy following the template
- "cta": The call to action
- "framework_used": Which master techniques you applied
- "why_this_works": Brief explanation of persuasion techniques used

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": f"how to write {copy_type} from scratch headline hook copywriting persuasion framework technique CTA {tone} tone"}


def _cold_email_template():
    return """COLD EMAIL TEMPLATE — FOLLOW EXACTLY:

SUBJECT: {under 40 chars, lowercase, personal, curiosity-driven}
Examples: "quick thought on {{company}}" / "your new launch" / "idea for {{desired_outcome}}"

LINE 1: {under 10 words, like you're texting}
Must reference something specific. If personalization available, use {{first_name}} or {{company}}.
Example: "{{first_name}}, saw {{company}} just announced [thing]."

BODY P1 (2 sentences max): {Name their pain in their context + what it's costing}
Must include 1 specific number.
Example: "Most {{industry}} teams I work with lose $12,000+/month to [pain]. Not because the product is bad — because [real reason]."

BODY P2 (1 sentence): {Your unique solution + one credential}
Example: "We built [solution] that fixes this — used by [name drop] to [result]."

BODY P3 (1 sentence, under 10 words): {The ask}
Example: "Worth 10 minutes?" / "Open to a quick thought?" / "Should I send the breakdown?"

P.S. (1 sentence): {Social proof, guarantee, or reason to act now}
Example: "P.S. We've done this for 40+ {{industry}} companies. Happy to share examples."

TOTAL: Under 120 words. Reads like a human."""


def _landing_page_template():
    return """LANDING PAGE TEMPLATE:

HEADLINE: {Under 80 chars. The #1 outcome + timeframe/number}
Example: "Get Your First 100 Qualified {{audience}} Leads in 90 Days"

SUBHEADLINE: {Under 120 chars. Who it's for + biggest objection handled}
Example: "For {{audience}} who want {{desired_outcome}} — without {{pain_points}}."

HERO CTA BUTTON: {Under 15 chars, specific promise}

SECTION 1 — THE PAIN: {3-5 bullets of what's going wrong for {{audience}}}
Each bullet: specific symptom they recognize.

SECTION 2 — THE SOLUTION: {3 steps of how it works, each with a name}
Step 1: [Name] — [One sentence]
Step 2: [Name] — [One sentence]
Step 3: [Name] — [One sentence]

SECTION 3 — THE PROOF: {Results. Social proof. Testimonials from {{industry}}.}

SECTION 4 — THE GUARANTEE: {Remove all risk. "If you don't [outcome], you don't pay."}

SECTION 5 — FINAL CTA: {One button. One reason to act now.}"""


def _ad_template():
    return """AD COPY TEMPLATE:

HOOK (under 50 chars, visible without expanding):
"MOST {{audience}} are doing [thing] wrong."
Or: "If you're a {{audience}} who wants {{desired_outcome}}, this is for you."

BODY (3-5 bullet points, 1-2 lines each, NO paragraphs):
• [Specific outcome number or timeframe]
• [Contrarian insight about {{industry}}]
• [What makes this different — {{differentiation}}]
• [Proof point with number]
• [Risk removal / guarantee]

CTA (under 30 chars, one action):
"Comment [word] and I'll send it." / "Get my free [thing] →" / "[Number] spots left"

NO paragraphs. NO "Learn More." NO "Shop Now." MUST feel like a friend's recommendation."""


def _vsl_template():
    return """VSL SCRIPT TEMPLATE:

0:00-0:30 — HOOK: "If you're a {{audience}} struggling with {{pain_points}}, this video will be the most important [X] minutes you spend today."

0:30-2:00 — THE PAIN: Describe the situation in THEIR words. "You've tried X, Y, Z. None worked. You're thinking maybe {{desired_outcome}} isn't possible for someone like you."

2:00-5:00 — THE MECHANISM: "Here's what changed everything. I call it the [Name]. 3 steps..."

5:00-10:00 — THE PROOF: Stack 3-5 results from real {{audience}}. Specific before/after numbers.

10:00-15:00 — THE OFFER: Core offer + bonuses + guarantee. "Total value: $X. Your price: $Y."

15:00-END — CTA x3: "Click the button below. It says [text]. Click it now." Repeat 3x."""
