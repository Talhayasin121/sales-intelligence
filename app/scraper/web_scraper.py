import asyncio
import requests
from bs4 import BeautifulSoup


async def _scrape_with_playwright(url: str) -> str:
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(url, wait_until="networkidle", timeout=10000)
        html = await page.content()
        await browser.close()
        return html


def _parse_html(html: str, url: str) -> dict:
    soup = BeautifulSoup(html, "lxml")

    headlines = []
    for tag in soup.find_all(["h1", "h2", "h3"]):
        text = tag.get_text(strip=True)
        if text and len(text) > 3:
            headlines.append({"tag": tag.name, "text": text})

    strong_texts = []
    for tag in soup.find_all("strong"):
        text = tag.get_text(strip=True)
        if text and len(text) > 5:
            strong_texts.append(text)

    hero_text = ""
    hero = soup.find("section") or soup.find("div", class_=lambda c: c and "hero" in c.lower() if c else False)
    if hero:
        hero_text = hero.get_text(strip=True)[:1000]

    ctas = []
    for tag in soup.find_all(["button", "a"]):
        text = tag.get_text(strip=True)
        if text and len(text) > 2 and len(text) < 100:
            href = tag.get("href", "")
            ctas.append({"text": text, "href": href, "tag": tag.name})

    testimonials = []
    for tag in soup.find_all(["blockquote"]):
        text = tag.get_text(strip=True)
        if text and len(text) > 20:
            testimonials.append(text)
    for tag in soup.find_all(["div", "section"]):
        cls = " ".join(tag.get("class", [])).lower()
        if "testimonial" in cls:
            text = tag.get_text(strip=True)
            if text and len(text) > 20:
                testimonials.append(text)

    pricing = ""
    for tag in soup.find_all(["table", "section", "div"]):
        text = tag.get_text(strip=True).lower()
        if "$" in text and any(w in text for w in ["price", "plan", "tier", "month", "year"]):
            pricing = tag.get_text(strip=True)[:2000]
            break

    sections = []
    for tag in soup.find_all(["section", "div"]):
        role = tag.get("role", "").lower()
        tag_class = " ".join(tag.get("class", [])).lower()
        tag_id = tag.get("id", "").lower()
        if any(k in tag_class + tag_id + role for k in ["hero", "feature", "testimonial", "pricing", "faq", "about", "service", "cta"]):
            h2 = tag.find("h2")
            section_title = h2.get_text(strip=True) if h2 else "untitled"
            sections.append({
                "title": section_title,
                "content_preview": tag.get_text(strip=True)[:300]
            })

    body_text = ""
    for tag in soup.find_all(["p", "li"]):
        text = tag.get_text(strip=True)
        if text and len(text) > 10:
            body_text += text + "\n"

    meta = {}
    for tag in soup.find_all("meta"):
        name = tag.get("name", tag.get("property", ""))
        content = tag.get("content", "")
        if name and content:
            meta[name] = content

    title_tag = soup.find("title")
    meta["title"] = title_tag.get_text(strip=True) if title_tag else ""

    return {
        "url": url,
        "headlines": headlines[:20],
        "strong_emphasis": strong_texts[:15],
        "hero_text": hero_text,
        "ctas": ctas[:30],
        "testimonials": testimonials[:10],
        "pricing": pricing,
        "sections": sections[:15],
        "body_text": body_text[:5000],
        "meta": meta,
    }


def scrape(url: str) -> dict:
    try:
        html = asyncio.run(_scrape_with_playwright(url))
    except Exception:
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        html = resp.text
    return _parse_html(html, url)
