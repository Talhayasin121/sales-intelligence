from app.agents.base import BaseAgent

SUBJECT_SYSTEM = """YOU WRITE SUBJECT LINES THAT FORCE OPENS. 47% of recipients decide to open or delete based on subject line alone. Yours must make opening the ONLY choice.

10 PROVEN SUBJECT LINE TYPES (generate at least 1 of each):

TYPE 1 — THE SPECIFIC OBSERVATION: Prove you looked at them. Use something real about their situation.
Pattern: "your [specific thing they own/do] [specific observation]"
Examples: "your electric bill is jumping 22% in July" / "your website headline has no number in it" / "saw you just hired 3 SDRs"
Must be under 35 chars. Lowercase. Reads like a text.

TYPE 2 — THE NUMBERS HOOK: Oddly specific number that demands explanation.
Pattern: "[specific number] [noun] [surprising action/result]"
Examples: "247 of your neighbors switched last month" / "83% of solar quotes are inflated $4200" / "the 47-cent email that made $28k"
The number creates instant credibility. Make it weirdly specific — 247, not "hundreds."

TYPE 3 — THE FIRST-NAME PATTERN: If you have their name, use it. If not, use a role or industry label.
Pattern: "[Name], [short observation or question under 25 chars]"
Examples: "John, your roof" / "Sarah, quick question" / "homeowner — 22% rate hike coming"
All lowercase. Feels like a text from someone who knows them.

TYPE 4 — THE QUESTION THEY ARE ALREADY ASKING: Mirror their internal dialogue.
Pattern: "[question about their situation]?"
Examples: "what would $0 electric bills do for you?" / "why do 80% of cold emails get deleted?" / "is your website costing you clients?"
Must be a question they have genuinely wondered about. Not a rhetorical setup.

TYPE 5 — THE CONTRARIAN TRUTH: Challenge what they believe.
Pattern: "most [people] are wrong about [topic]"
Examples: "most homeowners overpay by $2400/yr" / "everything you know about cold email is backwards" / "why your SEO agency is lying to you"
Must be backed by the body content. No clickbait.

TYPE 6 — THE BROKEN SENTENCE / CLIFFHANGER: Start a thought. Do not finish it. They MUST open to close the loop.
Pattern: "this one thing is..." or "the reason your..."
Examples: "this one solar stat..." / "the reason your leads..." / "when I saw your..."
Under 30 chars. Creates a psychological gap the brain needs to close.

TYPE 7 — THE EXTREME SPECIFICITY: Name a dollar amount, date, or exact timeframe.
Pattern: "$[specific dollar amount] in [timeframe] doing [specific thing]"
Examples: "saving $2847/year with one switch" / "the $47/month email tactic" / "June 15th — the deadline nobody told you about"
The number being oddly specific ($2847 not $3000) is what sells it.

TYPE 8 — THE TEXT-FROM-A-FRIEND: Under 20 chars. Feels completely casual.
Pattern: "[one or two words]"
Examples: "your roof" / "quick thought" / "savings?" / "today"
All lowercase. No punctuation. If it feels like marketing, rewrite.

TYPE 9 — THE "HOW" PATTERN: People love learning how something happened.
Pattern: "how [person like them] [achieved specific result]"
Examples: "how a Fresno homeowner cut bills $2847/yr" / "how we got 47 replies from one email" / "how 3 gyms filled their roster in 14 days"
Specific city, name, or number makes it real.

TYPE 10 — THE "DON'T / STOP" NEGATIVE PATTERN: Save them from a mistake.
Pattern: "don't [do thing] until you [get this info]" / "stop [doing thing]"
Examples: "don't sign a solar quote until you check this" / "stop paying peak rates" / "don't let another lead go cold"
Urgency without sleaze. Genuine warning.

CRITICAL RULES FOR EVERY LINE:
- Lowercase. Always. Capital letters = marketing = deleted.
- Under 45 characters. Under 30 wins more.
- NO exclamation marks. NO emojis. NO "RE:" "FWD:" "URGENT" tricks.
- NO spam-trigger words: free, act now, limited time, offer, guarantee, won, prize, winner, exclusive
- Must contain industry-specific language. If solar, say: solar, electric, bill, roof, panel, kWh, PG&E, meter, savings, rate, rebate.
- Must feel like a specific human wrote it to a specific human in 4 seconds.
- If the same subject line works for any industry, it fails. Delete it. Start over."""


class SubjectLineAgent(BaseAgent):
    name = "subject_line"
    system_prompt = SUBJECT_SYSTEM

    def run(self, input_data: dict) -> dict:
        topic = input_data.get("topic", "")
        audience = input_data.get("audience", "")
        body_context = input_data.get("body_context", "")

        user_prompt = f"""Generate 12 subject lines using the 10 types above. Use at least 8 different types. Mix them.

TOPIC: {topic}
AUDIENCE: {audience}
EMAIL CONTEXT: {body_context if body_context else 'Not provided'}

CRITICAL: Every subject line MUST reference specifics from the topic and audience.
If this is about solar: use solar, electric bill, PG&E, roof, panels, kWh, savings, rate, rebate, net metering.
If this is about SaaS: use churn, MRR, pipeline, demo, signup, retention, conversion, trial.
Be hyper-specific. Do NOT write generic lines. Write lines for THIS specific audience.

Return JSON:
{{"subject_lines": [12 strings, each under 45 chars], "top_pick": "single best subject line", "why_top_pick_works": "which type was used and why it beats the others for this audience", "formulas_used": "which types were applied", "open_rate_prediction": "e.g. 45-65%", "second_best": "second best alternative"}}

Output ONLY valid JSON."""

        return {"user_prompt": user_prompt, "rag_query": f"subject line headline formula specific result personal observation pattern interrupt cold email open rate {topic[:40]}"}
