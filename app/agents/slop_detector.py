import re

BANNED = [
    r'\bunlock\b', r'\bgame-changer\b', r'\brevolutionize\b', r'\bleverage\b',
    r'\bdelve\b', r'\btapestry\b', r'\bsynergy\b', r'\becosystem\b',
    r'ever-evolving landscape', r'cutting-edge', r'\bbest in class\b',
    r'world-class', r'state-of-the-art', r'\bgame.changer\b',
    r'I hope this email finds you well', r"I'm reaching out",
    r'In today\'s fast-paced world', r'Welcome to',
    r'We are excited to', r'quality service',
    r'\blearn more\b', r'\bget started\b', r'schedule a demo', r'\bsign up\b',
    r'click here', r'submit',
]

GENERIC_ADJECTIVES = [
    'outdated', 'ancient', 'modern', 'beautiful', 'amazing', 'stunning',
    'great', 'excellent', 'wonderful', 'fantastic', 'incredible', 'awesome',
    'terrible', 'horrible', 'ugly', 'clean', 'sleek', 'professional',
    'old', 'new', 'fresh', 'innovative', 'cutting-edge', 'best-in-class',
]

def check(text: str) -> dict:
    issues = []
    text_lower = text.lower()

    if '{{' in text or '}}' in text:
        issues.append({"type": "unfilled_template", "text": "Contains {{ }} template tags that were not substituted", "severity": "critical"})

    for pattern in BANNED:
        matches = re.findall(pattern, text_lower)
        for m in matches:
            issues.append({"type": "banned_phrase", "text": m, "severity": "high"})

    sentences = re.split(r'[.!?]+', text)
    for s in sentences:
        words = s.strip().split()
        if len(words) > 25:
            issues.append({
                "type": "long_sentence",
                "text": s.strip()[:80] + "...",
                "severity": "medium",
                "word_count": len(words),
            })

    for adj in GENERIC_ADJECTIVES:
        pattern = re.compile(r'\b' + re.escape(adj) + r'\b(?!.*\b(?:headline|CTA|button|section|page|copy|text|hero|price|nav|menu|footer|banner|block|quote)\b)', re.IGNORECASE)
        for match in pattern.finditer(text):
            context_start = max(0, match.start() - 30)
            context_end = min(len(text), match.end() + 30)
            context = text[context_start:context_end].replace('\n', ' ')
            if not re.search(r'(?i)(?:headline|CTA|button|section|page|copy|text|hero|price|nav|menu|banner|read|say|write|show)\s+["\u201c]', context):
                issues.append({
                    "type": "generic_adjective",
                    "text": f"'{match.group()}' used generically — '{context[:60]}'",
                    "severity": "high",
                })

    cta_patterns = [
        r'(?i)(schedule a (call|demo).*?){2,}',
        r'(?i)(click.*?(here|below|now).*?){2,}',
    ]
    for pat in cta_patterns:
        matches = re.findall(pat, text)
        if matches:
            issues.append({"type": "duplicate_cta", "text": str(matches[0]), "severity": "high"})

    total_words = len(text.split())
    if total_words < 30:
        issues.append({"type": "too_short", "text": f"Only {total_words} words", "severity": "high"})

    critical = len([i for i in issues if i["severity"] == "critical"])
    high = len([i for i in issues if i["severity"] == "high"])

    return {
        "passed": critical == 0 and high == 0,
        "issues": issues,
        "critical_count": critical,
        "total_issues": len(issues),
    }
