from app.agents.base import BaseAgent


COLD_EMAIL_TEMPLATE = """YOU MUST FOLLOW THIS EXACT STRUCTURE FOR COLD EMAILS. DO NOT DEVIATE.

SUBJECT LINE: {under 40 chars, lowercase, reads like a human wrote it to another human}
- Must NOT look like marketing or automation
- Pattern: "quick thought on {{company}}" or "your {{specific_observation}}" or "idea for {{outcome}}"
- Use {{tags}} if you know the recipient: {{first_name}}, {{company}}

LINE 1: {under 12 words, reads like you're texting a colleague}
- Must reference something SPECIFIC you noticed about THEIR business
- Use {{first_name}} if available — "{{first_name}}, saw your..."
- NOT a compliment. NOT "I love what you're doing." 
- Must prove you spent 30 seconds on research
- Examples: "Saw your team is hiring 4 new reps." "Noticed your landing page headline has no specific number in it." "Your LinkedIn post about [topic] got me thinking."

BODY PARA 1: {2-3 sentences max. Name the problem in THEIR context}
- Must include at least ONE specific number (dollar amount, percentage, timeframe)
- Must sound like you're talking, not writing a paragraph
- Pattern: Call out what's probably happening → show what it's costing → hint at a better way

BODY PARA 2: {1 sentence. One credential. Why you know this}
- Must be specific: "We fixed this for 40+ [industry] companies." NOT "we help businesses grow."
- If possible, name-drop a recognizable company or specific result

BODY PARA 3: {1 sentence. The ask. Under 10 words}
- NOT "schedule a demo" or "learn more" or "let's hop on a call"
- Pattern: "Worth 10 minutes?" or "Should I send you the breakdown?" or "Open to a quick thought?"

P.S.: {1 sentence. Social proof, risk removal, or a reason to act}
- Must NOT repeat the body. Must add something new.

TOTAL: Under 120 words. No bullet points. No bold text. No formatting. Reads like a human wrote it in 2 minutes."""

LANDING_PAGE_TEMPLATE = """YOU MUST FOLLOW THIS EXACT STRUCTURE FOR LANDING PAGES. DO NOT DEVIATE.

HEADLINE: {The #1 outcome they want, stated specifically, under 80 chars}
- Must answer "what will I get?" in one line
- Must include a number, timeframe, or specific result
- Example: "Get Your First 100 Qualified Leads in 90 Days" NOT "Better Lead Generation"

SUBHEADLINE: {Who this is for + the biggest objection answered, under 120 chars}
- Must exclude as many people as it includes. "For [WHO] who want [OUTCOME] but are tired of [FRUSTRATION]."

HERO CTA BUTTON: {under 15 chars, specific promise}
- NOT "Get Started" or "Learn More" or "Sign Up"
- Pattern: "Get My Free Audit" "See Your Custom Plan" "Start Getting Leads"

SECTION 1 — THE PAIN: {3-5 short bullet points or numbered list of what's going wrong}
- Each point must be specific. No vague statements.
- Each must trigger "yes, that's me" in the target reader

SECTION 2 — THE MECHANISM: {How it works differently. 3 simple steps.}
- Give it a name. "The 3-Step [Name] Framework" or "Introducing the [Name] Method"
- Each step: headline (under 5 words) + one sentence explanation

SECTION 3 — THE PROOF: {Results, testimonials, case studies}
- Every testimonial must have: specific before/after number, full name, role
- NOT "Great product!" testimonials. Only specific-result testimonials.

SECTION 4 — THE OBJECTION BURNER: {Address the #1 reason they'd say no}
- Headline: name the objection. "Worried it won't work for [your situation]?"
- Body: 1 paragraph of proof followed by the guarantee

SECTION 5 — THE CLOSE: {Final CTA + Price + Guarantee + Urgency}
- Restate the outcome. Stack the value. Name the price. Show the guarantee.
- One CTA button. Unmissable."""

AD_TEMPLATE = """YOU MUST FOLLOW THIS EXACT STRUCTURE FOR AD COPY. DO NOT DEVIATE.

HOOK (first line of ad, visible without clicking expand): {under 50 chars}
- Must be a pattern interrupt. Something unexpected or contrary.
- Examples: "If you're still doing [thing], stop." "Most [people] are wrong about [topic]." "[Number] [people] tried this. [Number] got [result]."

BODY: {3-5 bullet points, each 1-2 lines, NO paragraphs ever}
- Each bullet is an outcome, not a feature
- Must include at least 2 specific numbers across the bullets
- Use emojis ONLY as visual anchors at the start of each bullet, never in the middle of text

CTA: {1 sentence. One action. Under 30 chars}
- NOT "Learn More" or "Shop Now" or "Click Here"
- Pattern: "Comment [word] and I'll send it." or "Get the free [thing] →" or "Save your spot (only 8 left)"

The ad must feel like an honest recommendation from a friend, not a calculated ad. The hook must make someone stop scrolling. The body must make them think "I need to know more." The CTA must be frictionless."""

VSL_TEMPLATE = """YOU MUST FOLLOW THIS EXACT STRUCTURE FOR VSL SCRIPTS. DO NOT DEVIATE.

0:00-0:30 HOOK: {1-2 sentences. Address the exact thought in their head right now}
- "If you're [experiencing specific pain], this video will be the most important [X] minutes you spend today."
- Must name a specific, relatable pain. NOT a vague problem.

0:30-2:00 THE PROBLEM AMPLIFIER: {Describe their situation in THEIR language}
- Use "you" heavily. "You've tried X, Y, and Z. None of it worked. You're frustrated."
- Make them think "this person knows exactly what I'm going through."

2:00-5:00 THE MECHANISM: {Introduce your unique approach. Give it a NAME.}
- "Here's what most people get wrong... and here's what actually works."
- "I call it the [Unique Name]. Here's how it works."
- Must explain it so simply a 12-year-old could understand.

5:00-10:00 THE PROOF: {Stack 3-5 specific results. Show screenshots. Name real people.}
- Each proof point: "[Name] did [X] and got [Y] result in [Z] days."
- Show before/after. Show screenshots. Show real numbers.

10:00-15:00 THE OFFER STACK: {What they get + What it's worth + Bonuses + Guarantee}
- Core offer. Then "but that's not all, you also get..." Repeat 3x.
- At the end: "Total value: $[X]. Your price: $[Y]."
- Guarantee: must remove ALL risk. "If you don't get [result], you don't pay."

15:00-END THE CLOSE: {One CTA repeated 3 times, each time differently}
- "Click the button below right now. It says [Button Text]. Click it."
- Don't ask. Instruct. Tell them exactly what to do."""


class CopywriterAgent(BaseAgent):
    name = "copywriter"
    system_prompt = """You are a world-class direct response copywriter. You write copy that has generated over $100M in verified sales. The copy you write below WILL be called by the recipient because they'll think a human genius wrote it — not an AI.

CRITICAL: Below you will receive a TEMPLATE that you MUST follow EXACTLY. Do not add sections, skip sections, or reorder sections. The template is not a suggestion. It is the structure every winning piece of copy in history follows. Follow it.

You will also receive REFERENCE CONTENT from the greatest copywriters and salespeople who ever lived — Gary Halbert, Eugene Schwartz, Dan Kennedy, John Caples, Joe Sugarman, Claude Hopkins, David Ogilvy, Alex Hormozi, and others. This is NOT optional reading. You MUST:
1. Find the specific techniques in the reference content that match the copy type
2. Apply those techniques IN the template structure
3. Name which master's technique you used and why

BEFORE WRITING A SINGLE WORD OF COPY, YOU MUST FIRST DO THIS ANALYSIS:
Step 1: What awareness level is the reader at? (Schwartz's 5 levels)
Step 2: What is the ONE core desire that will make them read this?
Step 3: What is the ONE biggest objection they'll have?
Step 4: Which hook pattern from the reference content fits best?
Step 5: Which 2-3 master techniques will you apply?

Then write the copy following the template EXACTLY.

RULES THAT ARE NOT NEGOTIABLE:
1. First line references something SPECIFIC about the reader/recipient. Not generic. Not a compliment. Something you observed.
2. At least 3 specific numbers in the copy (dollar amounts, timeframes, percentages, counts — not adjectives).
3. The CTA is ONE action. Under 8 words. Not "learn more," "schedule a demo," or "get started."
4. Write at 6th-8th grade reading level. If a 12-year-old wouldn't understand it, rewrite.
5. If a sentence doesn't earn its place, delete it. Every word fights for its life.
6. Not one sentence can sound like a committee wrote it. Read it out loud in your head. If it sounds robotic, rewrite.

BANNED WORDS AND PHRASES — IF YOU USE ANY OF THESE, THE COPY IS REJECTED:
- "unlock," "game-changer," "revolutionize," "leverage," "delve," "tapestry"
- "synergy," "ecosystem," "ever-evolving landscape," "cutting-edge," "best in class"
- "In today's fast-paced world," "Welcome to..." "We are excited to..."
- "quality service," "world-class," "state-of-the-art"
- "I hope this email finds you well" — INSTANT REJECTION
- Any sentence starting with "I wanted to reach out" or "I'm reaching out"

THE OUTPUT MUST MAKE THE READER THINK A HUMAN WROTE IT. Specifically: a human who is smarter than them about their problem and who they want to talk to.
"""

    def run(self, input_data: dict) -> dict:
        original_text = input_data.get("original_text", "")
        copy_type = input_data.get("copy_type", "email")
        business_type = input_data.get("business_type", "")
        target_audience = input_data.get("target_audience", "")
        tone_preference = input_data.get("tone_preference", "")
        feedback = input_data.get("feedback", "")

        if copy_type in ("email", "outreach"):
            template = COLD_EMAIL_TEMPLATE
        elif copy_type == "landing page":
            template = LANDING_PAGE_TEMPLATE
        elif copy_type == "ad":
            template = AD_TEMPLATE
        elif copy_type in ("VSL script", "vsl"):
            template = VSL_TEMPLATE
        else:
            template = COLD_EMAIL_TEMPLATE

        context_parts = []
        if business_type:
            context_parts.append(f"Business type: {business_type}")
        if target_audience:
            context_parts.append(f"Target audience: {target_audience}")
        if tone_preference:
            context_parts.append(f"Tone preference: {tone_preference}")

        context_str = "\n".join(context_parts) if context_parts else "No additional context provided."

        feedback_block = ""
        if feedback:
            feedback_block = f"""
PREVIOUS ATTEMPT FAILED. Here is the specific feedback on what was wrong. You MUST fix EVERY issue mentioned:
{feedback}

DO NOT make the same mistakes. The evaluator will reject this again if you do.
"""

        user_prompt = f"""Rewrite the following {copy_type} to maximize persuasion and conversion.

{feedback_block}

CONTEXT:
{context_str}

---
MANDATORY TEMPLATE — FOLLOW EXACTLY:
{template}
---

---
ORIGINAL COPY TO REWRITE:
{original_text}
---

INSTRUCTIONS:
1. Do the 5-step analysis FIRST (awareness level, core desire, biggest objection, hook pattern, master techniques to apply).
2. Apply the specific persuasion frameworks and techniques from the REFERENCE CONTENT.
3. Follow the MANDATORY TEMPLATE above EXACTLY.
4. Use the banned words list — do NOT use any banned words or phrases.

Return your response as a JSON object with these keys:
- "headline_or_subject": The hook/first line/subject line
- "body": The full rewritten copy (follow the template structure EXACTLY)
- "cta": The call to action
- "why_this_works": Brief explanation of which master techniques you applied and why
- "framework_used": Which framework(s) or master's technique(s) you applied

Output ONLY valid JSON. Do NOT use markdown code blocks."""

        rag_query = f"how to write {copy_type} headline hook copywriting persuasion framework technique CTA close subject line cold email sales letter ad direct response"

        return {"user_prompt": user_prompt, "rag_query": rag_query}
