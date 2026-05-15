# AI Sales Intelligence System — Complete Documentation

## Overview

A local-first AI system for sales copywriting, persuasion engineering, and conversion optimization. Generates cold emails, landing pages, ads, VSL scripts, social posts, sales letters, subject lines, and CTAs using the exact techniques of the world's greatest copywriters and salespeople.

**Backend:** Python + FastAPI  
**LLM:** OpenCode Zen (DeepSeek V4 Flash) — `https://opencode.ai/zen/go/v1`  
**Vector Store:** Qdrant (in-memory, ephemeral)  
**Embeddings:** sentence-transformers (`all-MiniLM-L6-v2`, 384-dim)  
**Scraping:** Playwright (headless Chromium) + BeautifulSoup  
**Frontend:** Custom HTML/CSS/JS with Tailwind CSS (dark theme, premium design)

---

## Architecture

```
User Browser (localhost:8501)
       │
       ▼
FastAPI Server (server.py)
       │
       ├── /api/generate   → unified_pipeline.py → UnifiedCopyAgent → DeepSeek V4 Flash
       ├── /api/rewrite    → rewrite_pipeline.py → CopywriterAgent  → DeepSeek V4 Flash
       ├── /api/audit      → audit_pipeline.py   → AuditorAgent     → DeepSeek V4 Flash
       ├── /api/subjects   → SubjectLineAgent    → DeepSeek V4 Flash
       ├── /api/ctas       → CTAGeneratorAgent   → DeepSeek V4 Flash
       ├── /api/styles     → Returns 9 master styles
       └── /api/health     → Health check
              │
              ▼
       RAG System (app/rag/)
       ├── qdrant_store.py — Qdrant in-memory vector store
       ├── embedder.py     — sentence-transformers embeddings  
       └── seeder.py       — Populates Qdrant on first use
              │
              ▼
       Knowledge Base (app/knowledge/base_content.py)
       └── 127 curated chunks from 28 world-class masters
```

### Data Flow Per Request

```
User Input → UI (static/index.html) → fetch() → FastAPI endpoint
                                                      │
                                          app/pipeline/*.py
                                                      │
                                          Agent (system prompt + template)
                                                      │
                                          app/rag/qdrant_store.search()
                                          (finds 8 relevant master chunks)
                                                      │
                                          app/llm/groq_client.py
                                          (OpenAI SDK → OpenCode Zen)
                                                      │
                                          JSON response → UI renders output
```

---

## Complete File Structure

```
newa/
├── server.py                          # FastAPI entry point (all API endpoints)
├── .env                               # API keys and config
├── .env.example                       # Template for .env
├── pyproject.toml                     # Python project config & dependencies
│
├── app/                               # Core application package
│   ├── __init__.py
│   ├── config.py                      # All configuration constants
│   │
│   ├── agents/                        # AI agents (one per task type)
│   │   ├── __init__.py
│   │   ├── base.py                    # BaseAgent ABC
│   │   ├── unified_copy.py            # Main generation agent (style-aware)
│   │   ├── styles.py                  # 9 master style system prompts
│   │   ├── copywriter.py              # Legacy copywriter (used by /rewrite)
│   │   ├── subject_line.py            # Subject line generator
│   │   ├── cta_generator.py           # CTA generator
│   │   ├── auditor.py                 # Website conversion auditor
│   │   ├── evaluator.py               # Copy quality evaluator (optional)
│   │   ├── critique.py                # Persuasion critique (optional)
│   │   ├── emotional.py               # Emotional tone analysis (optional)
│   │   ├── objection.py               # Objection analysis (optional)
│   │   └── scratch_writer.py          # Legacy scratch writer
│   │
│   ├── pipeline/                      # Orchestration pipelines
│   │   ├── __init__.py
│   │   ├── base.py                    # run_agent(), run_agent_text(), PipelineRunner
│   │   ├── unified_pipeline.py        # Generate copy pipeline (1 API call)
│   │   ├── rewrite_pipeline.py        # Rewrite copy pipeline (1 API call)
│   │   ├── audit_pipeline.py          # Website audit pipeline (1 API call)
│   │   └── scratch_pipeline.py        # Legacy scratch pipeline
│   │
│   ├── llm/                           # LLM provider layer
│   │   ├── __init__.py
│   │   └── groq_client.py             # OpenAI-compatible client (OpenCode Zen)
│   │
│   ├── rag/                           # Retrieval-Augmented Generation
│   │   ├── __init__.py
│   │   ├── qdrant_store.py            # Qdrant in-memory vector store
│   │   ├── embedder.py                # sentence-transformers wrapper
│   │   └── seeder.py                  # Seeds Qdrant with knowledge base
│   │
│   ├── knowledge/                     # Embedded persuasion knowledge
│   │   ├── __init__.py
│   │   └── base_content.py            # 127 curated chunks from 28 masters
│   │
│   ├── scraper/                       # Website scraping
│   │   ├── __init__.py
│   │   └── web_scraper.py             # Playwright + BeautifulSoup
│   │
│   └── memory/                        # Session storage (ephemeral)
│       ├── __init__.py
│       └── session.py                 # In-memory dict for rewrites/audits
│
├── static/                            # Frontend (served by FastAPI)
│   └── index.html                     # Complete SPA — 5 panels, Tailwind CSS
│
└── ui/                                # Legacy Streamlit UI (unused)
    ├── __init__.py
    ├── components.py
    ├── gen_view.py
    ├── rewrite_view.py
    ├── audit_view.py
    ├── subject_view.py
    ├── cta_view.py
    └── history_view.py
```

---

## Configuration (`app/config.py`)

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENCODE_API_KEY` | from `.env` | OpenCode Zen API key |
| `OPENCODE_MODEL` | `deepseek-v4-flash` | Which model to use |
| `OPENCODE_BASE_URL` | `https://opencode.ai/zen/go/v1` | API endpoint |
| `QUALITY_THRESHOLD` | `70` | Minimum score for passing (unused in optimized mode) |
| `MAX_RETRIES` | `1` | Max LLM retry attempts |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Sentence transformer model |
| `VECTOR_DIM` | `384` | Embedding vector dimension |
| `QDRANT_COLLECTION` | `sales_knowledge` | Qdrant collection name |
| `RAG_TOP_K` | `8` | Number of chunks retrieved per query |
| `RAG_SCORE_THRESHOLD` | `0.55` | Minimum similarity score (unused, Qdrant local mode bug) |
| `GUARDRAILS` | (see below) | Injected into every system prompt |

### Guardrails (injected into every LLM call)

```
- Write like a human — conversational rhythm, natural phrasing
- NEVER use: "unlock", "game-changer", "revolutionize", "leverage", "delve", 
  "tapestry", "ever-evolving landscape", "synergy", "ecosystem"
- NEVER start with "In today's..." or "Welcome to..."
- Use specificity: numbers, names, exact outcomes, real scenarios
- Lead with the reader's internal dialogue — mirror their thoughts
- One idea per sentence when possible
- Write at a 6th-8th grade reading level
- If it sounds like corporate marketing, delete it and start over
- Prioritize clarity over cleverness
- End every piece with a single clear action
```

---

## LLM Layer (`app/llm/groq_client.py`)

Uses the `openai` Python SDK with a custom `base_url` pointing to OpenCode Zen.

### Functions

#### `chat(system_prompt, user_prompt, rag_context=None, temperature=0.7, max_retries=2) -> str`
Sends a chat completion. Injects guardrails into the system prompt. If `rag_context` is provided, appends it as `## REFERENCE CONTENT:\n{rag_context}` to the system prompt. Retries on failure with 2s backoff.

#### `chat_json(system_prompt, user_prompt, rag_context=None, temperature=0.4, max_retries=2) -> dict`
Same as `chat()` but adds "Output ONLY valid JSON" to the prompt. Cleans markdown code fences from the response. Falls back to a second call with stricter instructions if JSON parsing fails.

### Model Temperatures

| Agent | Temperature | Reason |
|-------|-------------|--------|
| copywriter / unified_copy | 0.8 | Creative writing needs variety |
| critique / auditor | 0.4 | Analytical — needs consistency |
| emotional / evaluator | 0.2 | Scoring/classification — needs precision |
| objection | 0.5 | Balanced |
| subject_line / cta_generator | 0.6 | Creative but structured |

---

## RAG System

### Embedding (`app/rag/embedder.py`)

Wraps `sentence-transformers/all-MiniLM-L6-v2` which produces 384-dimensional vectors. Model is loaded once and cached globally. Supports single-text `embed()` and batch `embed_batch()`.

### Qdrant Store (`app/rag/qdrant_store.py`)

- **Mode:** In-memory (`QdrantClient(":memory:")`) — ephemeral, no disk persistence
- **Collection:** `sales_knowledge`
- **Distance:** Cosine
- **Vector size:** 384 (matching the embedding model)

**Key functions:**
- `init_collection()` — Creates the collection if it doesn't exist (idempotent)
- `clear_collection()` — Deletes and recreates the collection
- `index_chunks(chunks)` — Embeds and upserts chunks into Qdrant
- `search(query_text, top_k, score_threshold)` — Embeds query, searches Qdrant, returns payloads

### Seeder (`app/rag/seeder.py`)

Called once (on first use, tracked by `_seeded` flag in `pipeline/base.py`). Clears the collection and indexes all 127 chunks from the knowledge base. Takes ~2-5 seconds on startup.

### Retrieval Flow

```
1. Agent's run() method returns {"user_prompt": "...", "rag_query": "..."}
2. pipeline/base.py::run_agent() calls _get_rag_context(rag_query)
3. _get_rag_context() calls rag_search() with config.RAG_TOP_K (8)
4. Qdrant returns top-8 most similar chunks by cosine distance
5. Chunks formatted as: "[framework | emotional_trigger]\n{text}" with "---" separators
6. Injected into system prompt as "## REFERENCE CONTENT:\n{formatted_chunks}"
7. LLM receives the reference content alongside the agent's system prompt
```

### Retrieval Verification

For a query like `"how to write cold email headline hook copywriting persuasion framework technique"`, Qdrant returns (scores ~0.43-0.52 cosine distance):
- Robert Collier — Enter The Conversation
- Alex Hormozi — Cold Email Framework  
- Dan Kennedy — The 'Why Should I?' Test
- Ben Settle — Infotainment Email Style
- Frank Kern — Behavioral Dynamic Response
- Clayton Makepeace — 'Who Else Wants...' Headline Formula
- John Caples — You Can't Judge Copy By Reading It
- Andre Chaperon — Soap Opera Sequence

---

## Knowledge Base (`app/knowledge/base_content.py`)

127 curated chunks covering every aspect of persuasion, copywriting, and sales. Each chunk is a Python dict with metadata tags for filtering.

### Chunk Schema

```python
{
    "text": "The actual content — written in sales-trainer voice, 100-500 words",
    "framework": str,          # halbert, ogilvy, hormozi, dan_kennedy, sugarman, etc.
    "objection_type": str,     # price, trust, authority, need, urgency, timing
    "awareness_level": str,    # unaware, problem_aware, solution_aware, product_aware
    "funnel_stage": str,       # top, middle, bottom
    "emotional_trigger": str,  # fear, greed, exclusivity, belonging, curiosity, urgency, trust
    "offer_type": str,         # service, product, consultation, info_product, generic
    "industry": str,           # generic, b2b, d2c, saas
}
```

### Framework Distribution (28 unique frameworks)

| Framework | Master | Chunks | Focus |
|-----------|--------|--------|-------|
| `halbert` | Gary Halbert | 4 | Hungry crowd, Coat of Arms, A-Pile/B-Pile, Dollar Bill letter |
| `ogilvy` | David Ogilvy | 4 | Research-first, 600-word rule, Rolls-Royce, Hathaway |
| `hormozi` | Alex Hormozi | 12 | Grand Slam Offer, Value Equation, Offer Stack, Cold Email, Guarantees, Pricing |
| `dan_kennedy` | Dan Kennedy | 4 | Why Should I? test, P.S. strategy, Takeover positioning, Magnetic Message |
| `sugarman` | Joe Sugarman | 4 | Slippery slope, 31 triggers, Seed of curiosity, But Wait formula |
| `caples` | John Caples | 4 | Headline mastery, Cash register test, Piano ad, English mistakes ad |
| `carlton` | John Carlton | 3 | One-Legged Golfer, Big Whopping Promise, Raw personal style |
| `bencivenga` | Gary Bencivenga | 2 | Bencivenga Bullets, Control is King |
| `makepeace` | Clayton Makepeace | 2 | Who Else Wants formula, Total Package |
| `schwab` | Victor Schwab | 2 | 10 Greatest Headlines, 5 Key Elements |
| `hopkins` | Claude Hopkins | 3 | Pre-emptive Claims, Scientific Advertising, Pepsodent |
| `collier` | Robert Collier | 2 | Enter the Conversation, Art of Letter Writing |
| `voss` | Chris Voss | 2 | Tactical Empathy, "That's Right" breakthrough |
| `belfort` | Jordan Belfort | 2 | Straight Line, Three 10s |
| `klaff` | Oren Klaff | 2 | Frame Control, Croc Brain / Novelty Theory |
| `cialdini` | Robert Cialdini | 3 | 7 Principles of Influence, Pre-Suasion, Reciprocity |
| `brunson` | Russell Brunson | 3 | Hook-Story-Offer, Dream 100, Epiphany Bridge |
| `ben_settle` | Ben Settle | 2 | Infotainment Email Style |
| `andre_chaperon` | Andre Chaperon | 1 | Soap Opera Sequence (5-day email) |
| `jim_camp` | Jim Camp | 1 | Start with No |
| `blair_warren` | Blair Warren | 1 | One Sentence Persuasion Formula |
| `spin` | Neil Rackham | 2 | SPIN Selling methodology |
| `chet_holmes` | Chet Holmes | 1 | Buyer's Pyramid |
| `tom_hopkins` | Tom Hopkins | 2 | Tie-Downs, Objection Reversal |
| `frank_kern` | Frank Kern | 2 | 4-Day Cash Machine, Behavioral Dynamic Response |
| `jon_benson` | Jon Benson | 1 | VSL Script Structure (0-7 min) |
| `drayton_bird` | Drayton Bird | 2 | 3 Questions, Test Everything |
| `zig_ziglar` | Zig Ziglar | 1 | People Buy Feelings |
| `brian_tracy` | Brian Tracy | 1 | Law of Six |
| `breakthrough_advertising` | Eugene Schwartz | 3 | 5 Awareness Levels, Mass Desire, 5-Second Rule |
| `sales_mistakes` | Various | 10+ | Common mistakes to avoid |
| `cold_email` | Various | 10+ | Proven cold email templates |
| `direct_response` | Various | 20+ | Universal principles |

---

## Agents

### Base Agent (`app/agents/base.py`)

```python
class BaseAgent(ABC):
    name: str
    system_prompt: str

    @abstractmethod
    def run(self, input_data: dict) -> dict:
        """Returns {"user_prompt": str, "rag_query": str}"""
```

Agents do NOT call the LLM directly. They format prompts and return structured dicts. The `run_agent()` function in `pipeline/base.py` handles LLM invocation, RAG context injection, and JSON parsing.

### UnifiedCopyAgent (`app/agents/unified_copy.py`)

The primary generation agent. Supports 9 master styles, 8 copy categories, and dual input modes (structured form or free prompt).

**Constructor:** `UnifiedCopyAgent(style_key="hormozi")` — loads the appropriate master system prompt from `styles.py`.

**Input fields:** `prompt_mode`, `custom_prompt`, `category`, `offer`, `audience`, `industry`, `pain_points`, `desired_outcome`, `key_benefits`, `differentiation`, `price`, `personalization`, `recipient_info`, `extra_context`, `feedback`

**Output:** `{"headline_or_subject", "body", "cta", "framework_used", "why_this_works"}`

**8 Category Templates (built-in, mandatory structure):**

| Category | Key Template Elements |
|----------|----------------------|
| `cold_email` | Subject (under 40 chars, lowercase), Line 1 (specific observation), Body P1 (pain + cost), Body P2 (credential), Body P3 (low-friction ask), P.S. |
| `follow_up` | Subject (reference previous), Line 1 (no apologies), Body (new value), Body (re-ask easier), P.S. |
| `warm_email` | Subject (casual, inside-reference), Line 1 (connection reference), Body P1 (context + what's in it), Body P2 (specific ask) |
| `sales_letter` | Headline, Subheadline, Dear Reader, The Problem, The Mechanism, The Proof, The Offer, The Close, P.S., P.P.S. |
| `landing_page` | Above fold (headline, subheadline, CTA), Section 1 (pain bullets), Section 2 (3 named steps), Section 3 (proof), Section 4 (objection burner), Section 5 (final CTA + urgency) |
| `ad_copy` | Hook (under 50 chars), Body (3-5 bullets, NO paragraphs), CTA (under 30 chars) |
| `social_post` | Hook (under 80 chars), Body (under 250 words, story/insight), 12 blank lines, CTA (engagement bait) |
| `vsl_script` | 0:00-0:30 Hook, 0:30-2:00 Pain, 2:00-5:00 Mechanism, 5:00-10:00 Proof, 10:00-15:00 Offer, 15:00-End CTA x3 |

### Master Styles (`app/agents/styles.py`)

9 world-class copywriter personas, each with a unique system prompt, tone, and signature moves:

| Key | Master | Voice | Signature Moves |
|-----|--------|-------|-----------------|
| `hormozi` | Alex Hormozi | Direct, mathematical, brutally honest | Value Equation, Grand Slam Offer, Give-Give-Give-Ask |
| `halbert` | Gary Halbert | Personal, story-driven | Coat of Arms, Dollar Bill letter, A-Pile/B-Pile |
| `ogilvy` | David Ogilvy | Authoritative, fact-driven | 700-page research, specific engineering facts, long copy |
| `kennedy` | Dan Kennedy | Contrarian, confrontational, No-B.S. | Why Should I? test, Takeover positioning, P.S. stacking |
| `sugarman` | Joe Sugarman | Psychological, curious | Slippery slope, 31 triggers, "But wait!" stacking |
| `carlton` | John Carlton | Raw, conversational, street-smart | Big Whopping Promise, One-Legged Golfer, raw personal |
| `schwartz` | Eugene Schwartz | Strategic, precise | 5 Awareness Levels, Mass desire, 5-second rule |
| `belfort` | Jordan Belfort | Commanding, urgent | Straight Line, Three 10s, pain quantification |
| `voss` | Chris Voss | Calm, strategic | Tactical empathy, mirroring, calibrated questions |

### SubjectLineAgent (`app/agents/subject_line.py`)

Generates 10 subject lines using 8 hardcoded formula categories:
1. **Specific Result** — `"{name} saved ${amount} in {timeframe}"`
2. **Personal Observation** — `"your {specific observation about their situation}"`
3. **Curiosity Gap** — `"the one {thing} that {unexpected outcome}"`
4. **Question They're Asking** — asks what they're already thinking
5. **Contrarian** — `"most {people} are wrong about {topic}"`
6. **Quick Casual** — under 25 chars, like texting
7. **Specific Number + Curiosity** — `"{number} {people} {did something unexpected}"`
8. **Negative/Don't Pattern** — `"don't {do thing} until you {get info}"`

Every subject line must be under 45 characters, lowercase, and read like a human texted it.

### CTAGeneratorAgent (`app/agents/cta_generator.py`)

Generates 8 CTAs using hardcoded formula categories:
1. **Micro-Commitment** — lowest possible ask, removes all risk
2. **Benefit-Driven** — names the outcome, not the action
3. **Curiosity-Driven** — creates an open loop
4. **Urgency-Driven** — real reason to act now
5. **Risk-Reversal** — removes their fear, you take the risk
6. **Direct Instruction** — under 5 words
7. **Assumptive** — assume they're already in
8. **Social Proof** — leverage what others are doing

Banned CTAs: "Learn More", "Get Started", "Sign Up", "Submit", "Click Here"

### Other Agents

| Agent | Purpose | Active |
|-------|---------|--------|
| `CopywriterAgent` | Legacy copy rewriter with strict templates | Used by `/api/rewrite` |
| `AuditorAgent` | Website conversion analysis | Used by `/api/audit` |
| `EvaluatorAgent` | Copy quality scoring (8 dimensions + penalties) | Optional, not used in optimized pipeline |
| `CritiqueAgent` | Persuasion critique (hook, emotion, clarity, objections, CTA) | Legacy, not used in optimized pipeline |
| `EmotionalAgent` | Emotional tone analysis (triggers, journey, specificity) | Legacy |
| `ObjectionAgent` | Unaddressed objection detection with rebuttal suggestions | Legacy |
| `ScratchWriterAgent` | Legacy scratch writer with templates | Not used |

---

## Pipelines

### `run_agent(agent, input_data) -> dict` (`app/pipeline/base.py`)

The core function that every pipeline uses:
1. Seeds Qdrant (first call only)
2. Calls `agent.run(input_data)` to get `{user_prompt, rag_query}`
3. Calls `_get_rag_context(rag_query)` to retrieve 8 relevant chunks
4. Calls `chat_json(system_prompt, user_prompt, rag_context, temperature)`
5. Returns the parsed JSON dict

### Generate Pipeline (`app/pipeline/unified_pipeline.py`)

**1 API call** — creates a `UnifiedCopyAgent` with the selected style, calls `run_agent()`, returns the result. No evaluator, no retry loop (optimized for minimal token usage).

### Rewrite Pipeline (`app/pipeline/rewrite_pipeline.py`)

**1 API call** — creates a `CopywriterAgent`, calls `run_agent()` with the original text, returns the rewritten copy. Streamlined from the original 5-agent pipeline.

### Audit Pipeline (`app/pipeline/audit_pipeline.py`)

**1 API call** — scrapes the URL with Playwright/BeautifulSoup, passes structured page data to `AuditorAgent`, returns conversion analysis with prioritized fixes.

---

## Website Scraper (`app/scraper/web_scraper.py`)

### Pipeline
```
Playwright (headless Chromium) → extract HTML → BeautifulSoup parse → structured dict
```

### Extracted Data

| Key | Extraction Method | Description |
|-----|------------------|-------------|
| `headlines` | h1, h2, h3 | All headline-level text, limited to 20 |
| `strong_emphasis` | strong tags | Emphasized text, limited to 15 |
| `hero_text` | section/.hero | Hero section text, first 1000 chars |
| `ctas` | button, a[href] | Button text, link text, destination, tag, limited to 30 |
| `testimonials` | blockquote, .testimonial classes | Quote text, limited to 10 |
| `pricing` | tables, .pricing elements | Price information, first 2000 chars |
| `sections` | section/div with hero/feature/testimonial/pricing/faq classes | Section hierarchy, limited to 15 |
| `body_text` | p, li | All readable body copy, first 5000 chars |
| `meta` | meta tags, title | SEO metadata |

### Error Handling
- Timeout: 10s max via Playwright (network idle)
- Fallback: Playwright failure → `requests.get()` + BeautifulSoup
- Single page only, no crawling

---

## Memory System (`app/memory/session.py`)

Ephemeral in-memory storage (Python dict). Lost on server restart.

```python
_session = {
    "rewrites": [],    # List of {original, rewritten, score, copy_type}
    "audits": [],      # List of {url, score, fixes}
    "preferences": {}, # Key-value preferences
}
```

Functions: `save_rewrite()`, `save_audit()`, `get_history()`, `set_preference()`, `get_preference()`

---

## Frontend (`static/index.html`)

Single-page application (SPA) built with vanilla JS + Tailwind CSS CDN. No build step required.

### Design System

| Element | Value |
|---------|-------|
| Page background | `#08080d` |
| Card background | `#111118` |
| Elevated card | `#181820` |
| Border | `#1c1c28` |
| Accent | `#8b5cf6` (violet) |
| Success | `#34d399` (emerald) |
| Warning | `#fbbf24` (amber) |
| Danger | `#f87171` (red) |
| Font | Inter (Google Fonts) |
| Corner radius | 8-12px consistently |
| Transitions | 150ms ease on all interactive elements |

### 5 Panels

1. **Generate Copy** — Structured form (offer, audience, pain, outcome, advanced) or free prompt mode. Category selector (8 types). Industry selector (14 industries). Master style cards (3-column grid, 9 masters with colored dots, hover/selected states). Segmented control for input mode (pill-shaped, smooth active state). Clean output display with score ring and expandable breakdown.

2. **Rewrite Copy** — Two-column layout: paste original on left, see rewritten on right. Copy type selector. Business field.

3. **Website Audit** — URL input with audit button. Score display with ring. Prioritized fixes in ranked cards with severity indicators. Headline and CTA alternatives in side-by-side columns.

4. **Subject Lines** — Topic, audience, and context fields. Top pick displayed in a highlighted card with predicted open rate. All 10 subject lines displayed as styled cards.

5. **CTA Generator** — Offer, audience, desired action, and medium selectors. Top pick in highlighted card. All 8 formula types displayed in a 2-column grid. Full options list below.

### Sidebar
- Slightly darker background (`#0b0b12`) to distinguish from main content
- 5 navigation items with SVG icons
- Active state: violet-tinted background + purple text
- Stats footer: "127 frameworks indexed • 9 master styles • 8 copy categories"

### Error Handling
- API connection errors: red error card with suggestions
- Rate limit errors: specific message about Groq free tier limits
- All errors caught in try/catch with user-friendly display

---

## API Endpoints (`server.py`)

All endpoints are POST (except `/api/styles` and `/api/health` which are GET).

### POST `/api/generate`
Generates copy from scratch using the selected master style.

**Request body (GenerateRequest):**
```json
{
  "style": "hormozi",
  "category": "cold_email",
  "prompt_mode": false,
  "custom_prompt": "",
  "offer": "Free solar savings audit",
  "audience": "California homeowners",
  "industry": "Solar / Energy",
  "pain_points": "Rising bills, blackouts",
  "desired_outcome": "$0 electric bill",
  "key_benefits": "Save $2,400/yr, 25yr warranty",
  "differentiation": "5-star rated, 300+ reviews",
  "price": "$0 down, $99/mo",
  "personalization": false,
  "recipient_info": "",
  "extra_context": ""
}
```

**Response:**
```json
{
  "headline": "your electric bill is about to jump 22%",
  "body": "Homeowner,\n\nPG&E just filed for another rate hike...",
  "cta": "See your savings →",
  "framework_used": "Hormozi Value Equation + Cold Email Framework",
  "why_this_works": "Opens with personal observation...",
  "total_score": 0,
  "passed": true,
  "penalties": [],
  "dimensions": {}
}
```

### POST `/api/rewrite`
Rewrites existing copy. Uses the old CopywriterAgent with strict templates.

### POST `/api/audit`
Scrapes and analyzes a website URL for conversion issues.

### POST `/api/subjects`
Generates 10 subject lines for a given topic, audience, and email context.

### POST `/api/ctas`
Generates 8 CTAs (one per formula type) for a given offer and audience.

### GET `/api/styles`
Returns all 9 master styles with their names, tones, and frameworks.

### GET `/api/health`
Returns `{"status": "ok"}`.

---

## How to Run

### Prerequisites
- Python 3.12+
- API key for OpenCode Zen (DeepSeek V4 Flash)

### Setup

```bash
# Install dependencies
py -m pip install fastapi uvicorn openai sentence-transformers qdrant-client playwright beautifulsoup4 pydantic requests python-dotenv lxml

# Install Playwright browser
py -m playwright install chromium

# Set up environment
Copy-Item .env.example .env
# Edit .env and add your OPENCODE_API_KEY
```

### Launch

```bash
py -m uvicorn server:app --host 0.0.0.0 --port 8501
```

Then open `http://localhost:8501` in a browser.

### Running in Background (Windows)

```powershell
Start-Process -NoNewWindow -FilePath "py" -ArgumentList "-m uvicorn server:app --host 0.0.0.0 --port 8501 --log-level warning" -WorkingDirectory "C:\AAA COURSE\newa"
```

---

## Dependencies

| Package | Version (min) | Purpose |
|---------|---------------|---------|
| `fastapi` | 0.100+ | API framework |
| `uvicorn` | 0.27+ | ASGI server |
| `openai` | 1.0+ | LLM client (OpenAI-compatible) |
| `sentence-transformers` | 2.7+ | Text embeddings |
| `qdrant-client` | 1.9+ | Vector database |
| `playwright` | 1.42+ | Headless browser scraping |
| `beautifulsoup4` | 4.12+ | HTML parsing |
| `lxml` | 5.1+ | Fast XML/HTML parser |
| `pydantic` | 2.6+ | Data validation |
| `requests` | 2.31+ | HTTP client (scraper fallback) |
| `python-dotenv` | 1.0+ | Environment variable loading |

---

## Performance Notes

- **First request latency:** ~5-8 seconds for sentence-transformers model download + Qdrant seeding (one-time)
- **Subsequent requests:** ~3-10 seconds depending on prompt length and model response time
- **Token usage:** ~2,000-4,000 tokens per generation (system prompt + RAG context + user prompt + response)
- **1 API call per generation** (optimized pipeline, no evaluator retry loop)

---

## Out of Scope (Explicitly Not Included)

- Multi-user support / authentication
- Persistent database (all ephemeral)
- Multi-page website crawling
- Deployment to production hosting
- Real-time collaboration
- A/B testing of copy variants
- Analytics dashboard
- Email sending capability
- Payment processing
- Mobile app
