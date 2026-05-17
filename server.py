import asyncio
import json
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Sales Intelligence API")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class GenerateRequest(BaseModel):
    style: str = "hormozi"
    category: str = "cold_email"
    prompt_mode: bool = False
    custom_prompt: str = ""
    offer: str = ""
    audience: str = ""
    industry: str = ""
    pain_points: str = ""
    desired_outcome: str = ""
    key_benefits: str = ""
    differentiation: str = ""
    price: str = ""
    personalization: str = "generic"
    hyper_url: str = ""
    recipient_info: str = ""
    extra_context: str = ""


class RewriteRequest(BaseModel):
    original_text: str
    copy_type: str = "email"
    business_type: str = ""
    target_audience: str = ""


class AuditRequest(BaseModel):
    url: str


class SubjectRequest(BaseModel):
    topic: str
    audience: str = ""
    body_context: str = ""


class CTARequest(BaseModel):
    offer: str
    audience: str = ""
    desired_action: str = "schedule a call"
    medium: str = "email"


@app.post("/api/generate")
async def generate(req: GenerateRequest):
    try:
        from app.pipeline.unified_pipeline import run_unified_pipeline

        personalization = req.personalization != "generic"
        extra = req.extra_context or ""

        scrape_msg = ""
        if req.personalization == "hyper" and req.hyper_url:
            try:
                from app.scraper.web_scraper import scrape
                page = await asyncio.to_thread(scrape, req.hyper_url)
                headlines = [h.get("text","") for h in page.get("headlines",[]) if h.get("text")]
                ctas = [c.get("text","") for c in page.get("ctas",[]) if c.get("text")]
                if headlines or ctas:
                    scrape_msg = f"SCRAPED FROM {req.hyper_url}:\nHeadlines: {' | '.join(headlines[:5])}\nCTAs: {' | '.join(ctas[:5])}\nHero text: {page.get('hero_text','')[:300]}"
                    extra = scrape_msg + "\n\n" + extra if extra else scrape_msg
            except Exception as e:
                import traceback
                traceback.print_exc()
                extra = extra + f"\n\nSCRAPING FAILED FOR {req.hyper_url}: {str(e)}"

        result = await asyncio.to_thread(run_unified_pipeline,
            style=req.style, category=req.category, prompt_mode=req.prompt_mode,
            custom_prompt=req.custom_prompt, offer=req.offer, audience=req.audience,
            industry=req.industry, pain_points=req.pain_points, desired_outcome=req.desired_outcome,
            key_benefits=req.key_benefits, differentiation=req.differentiation, price=req.price,
            personalization=personalization, recipient_info=req.recipient_info,
            extra_context=extra,
            hyper_mode=(req.personalization == "hyper" and bool(req.hyper_url)),
        )
    except Exception as e:
        msg = str(e)
        if "rate_limit" in msg.lower() or "429" in msg:
            raise HTTPException(429, "Rate limit reached. Try again shortly.")
        raise HTTPException(500, msg)

    rewrite = result.get("rewrite", {})
    body = rewrite.get("body", "")
    headline = rewrite.get("headline_or_subject", "")
    cta = rewrite.get("cta", "")

    import re
    body = re.sub(r'(?im)^\s*\d+\.\s*(?:PERSONAL OBSERVATION|THE PAIN|THE OFFER|THE WHY|THE ASK|REFERENCE LAST EMAIL|NEW VALUE|OFFER REPEATED|CONNECTION REFERENCE|WHY WRITING NOW|EXECUTIVE SUMMARY|THE PROBLEM|THE SOLUTION|INVESTMENT|GUARANTEE|NEXT STEP|SETUP|DISCOVERY|DEMO|CLOSE)(?:\s*\([^)]*\))?\s*:?\s*\n*', '', body)
    body = body.strip()

    from app.agents.slop_detector import check
    slop = check(f"{headline}\n{body}\n{cta}")

    return {
        "headline": headline,
        "body": body,
        "cta": cta,
        "framework_used": rewrite.get("framework_used", ""),
        "why_this_works": rewrite.get("why_this_works", ""),
        "total_score": slop.get("passed", True),
        "passed": slop.get("passed", True),
        "penalties": slop.get("issues", []),
        "slop": slop,
        "dimensions": {},
    }


@app.post("/api/rewrite")
async def rewrite(req: RewriteRequest):
    try:
        from app.pipeline.rewrite_pipeline import run_rewrite_pipeline
        result = await asyncio.to_thread(run_rewrite_pipeline,
            original_text=req.original_text, copy_type=req.copy_type,
            business_type=req.business_type, target_audience=req.target_audience,
        )
    except Exception as e:
        msg = str(e)
        if "rate_limit" in msg.lower() or "429" in msg:
            raise HTTPException(429, "Groq API rate limit. Free tier: 100K/day.")
        raise HTTPException(500, msg)
    rewrite = result.get("rewrite", {})
    score = result.get("score", {})
    return {
        "headline": rewrite.get("headline_or_subject", ""),
        "body": rewrite.get("body", ""),
        "cta": rewrite.get("cta", ""),
        "framework_used": rewrite.get("framework_used", ""),
        "total_score": score.get("total_score", 0),
        "passed": score.get("passed", False),
        "penalties": score.get("penalties", []),
        "dimensions": {k: score.get(k, 0) for k in [
            "hook_power","specificity","conversational_tone","clarity",
            "objection_handling","cta_quality"]},
    }


@app.post("/api/audit")
async def audit(req: AuditRequest):
    from app.pipeline.audit_pipeline import run_audit_pipeline
    result = await asyncio.to_thread(run_audit_pipeline, url=req.url)
    audit = result.get("audit", {})
    return {
        "conversion_score": audit.get("conversion_score", 0),
        "dimensions": {k: audit.get(k, 0) for k in [
            "headline_strength","cta_quality","offer_strength","trust_and_proof",
            "positioning","emotional_impact"]},
        "prioritized_fixes": audit.get("prioritized_fixes", []),
        "rewritten_headlines": audit.get("rewritten_headlines", []),
        "rewritten_ctas": audit.get("rewritten_ctas", []),
    }


@app.post("/api/subjects")
async def subjects(req: SubjectRequest):
    from app.agents.subject_line import SubjectLineAgent
    from app.pipeline.base import run_agent
    agent = SubjectLineAgent()
    result = await asyncio.to_thread(run_agent, agent,
        {"topic": req.topic, "audience": req.audience, "body_context": req.body_context})
    return result


@app.post("/api/ctas")
async def ctas(req: CTARequest):
    from app.agents.cta_generator import CTAGeneratorAgent
    from app.pipeline.base import run_agent
    agent = CTAGeneratorAgent()
    result = await asyncio.to_thread(run_agent, agent,
        {"offer": req.offer, "audience": req.audience,
         "desired_action": req.desired_action, "medium": req.medium})
    return result


@app.get("/api/styles")
async def get_styles():
    from app.agents.styles import MASTER_STYLES
    return {k: {"name": v["name"], "tone": v["tone"], "framework": v["framework"]}
            for k, v in MASTER_STYLES.items()}


class SequenceRequest(BaseModel):
    offer: str = ""
    audience: str = ""
    industry: str = ""
    touch_count: str = "5"
    channels: str = "email"


@app.post("/api/sequence")
async def build_sequence(req: SequenceRequest):
    try:
        from app.agents.sequence_builder import SequenceBuilderAgent
        from app.pipeline.base import run_agent
        agent = SequenceBuilderAgent()
        result = await asyncio.to_thread(run_agent, agent,
            {"offer": req.offer, "audience": req.audience, "industry": req.industry,
             "touch_count": req.touch_count, "channels": req.channels})
        return result
    except Exception as e:
        raise HTTPException(500, str(e))


@app.get("/api/health")
async def health():
    return {"status": "ok"}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
