from app.agents.auditor import AuditorAgent
from app.pipeline.base import run_agent
from app.scraper.web_scraper import scrape


def run_audit_pipeline(url: str) -> dict:
    page_data = scrape(url)

    auditor = AuditorAgent()
    audit_result = run_agent(auditor, {"scraped_page_data": page_data})

    return {
        "page_data": page_data,
        "audit": audit_result,
    }
