import streamlit as st

st.set_page_config(page_title="Sales Intelligence", page_icon="", layout="wide")

st.markdown("""
<style>
    .stApp { background: #0e1117; }
    .main-title { font-size: 1.8rem; font-weight: 800; color: #fff; letter-spacing: -0.5px; }
    .subtitle { color: #8b8b8b; font-size: 0.85rem; margin-bottom: 1.5rem; }
    .output-box { background: #1a1d24; border: 1px solid #2a2d35; border-radius: 8px; padding: 1.2rem; font-family: 'Courier New', monospace; white-space: pre-wrap; line-height: 1.6; font-size: 0.95rem; color: #e0e0e0; }
    .score-pass { color: #00e676; font-weight: 800; font-size: 2rem; }
    .score-warn { color: #ffab00; font-weight: 800; font-size: 2rem; }
    .score-fail { color: #ff5252; font-weight: 800; font-size: 2rem; }
    .section-divider { border-top: 1px solid #2a2d35; margin: 1rem 0; }
    div[data-testid="stSidebarNav"] { display: none; }
    button[kind="primary"] { background: #7c3aed !important; border: none !important; }
    button[kind="primary"]:hover { background: #6d28d9 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">Sales Intelligence</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Elite persuasion engine — Halbert · Ogilvy · Caples · Kennedy · Sugarman · Schwartz · Hormozi · Carlton · Belfort · Voss & 18+ masters</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Mode")
    mode = st.radio("", ["Generate Copy", "Rewrite Existing", "Website Audit", "Subject Lines", "CTA Generator"], label_visibility="collapsed")

    st.divider()

    st.markdown("### Category")
    category = st.selectbox("", [
        "cold_email", "follow_up", "warm_email", "sales_letter",
        "landing_page", "ad_copy", "social_post", "vsl_script",
    ], label_visibility="collapsed", format_func=lambda x: x.replace("_", " ").title())

    st.divider()

    st.markdown("### Master Style")
    style = st.selectbox("", [
        "hormozi", "halbert", "ogilvy", "kennedy", "sugarman",
        "carlton", "schwartz", "belfort", "voss",
    ], label_visibility="collapsed", format_func=lambda x: {
        "hormozi": "Alex Hormozi — Direct & Mathematical",
        "halbert": "Gary Halbert — Personal & Story-Driven",
        "ogilvy": "David Ogilvy — Authoritative & Factual",
        "kennedy": "Dan Kennedy — Contrarian & No-B.S.",
        "sugarman": "Joe Sugarman — Psychological & Curious",
        "carlton": "John Carlton — Raw & Conversational",
        "schwartz": "Eugene Schwartz — Strategic & Precise",
        "belfort": "Jordan Belfort — Commanding & Urgent",
        "voss": "Chris Voss — Calm & Tactical",
    }[x])

    st.divider()

    st.markdown("### Industry")
    industry = st.selectbox("", [
        "", "SaaS / Tech", "E-commerce / D2C", "B2B Services", "Real Estate",
        "Finance / Insurance", "Health / Wellness", "Solar / Energy",
        "Coaching / Consulting", "Agency / Marketing", "Education / Info Products",
        "Local Services", "Medical / Dental", "Legal", "Other",
    ], label_visibility="collapsed")

if mode == "Generate Copy":
    from ui.gen_view import show_gen_tab
    show_gen_tab(category, style, industry)

elif mode == "Rewrite Existing":
    from ui.rewrite_view import show_rewrite_tab
    show_rewrite_tab()

elif mode == "Website Audit":
    from ui.audit_view import show_audit_tab
    show_audit_tab()

elif mode == "Subject Lines":
    from ui.subject_view import show_subject_tab
    show_subject_tab()

elif mode == "CTA Generator":
    from ui.cta_view import show_cta_tab
    show_cta_tab()
