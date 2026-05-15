import streamlit as st
from app.pipeline.audit_pipeline import run_audit_pipeline
from app.memory.session import save_audit


def show_audit_tab():
    url = st.text_input("Website URL", placeholder="https://example.com", label_visibility="collapsed")
    if st.button("Audit", type="primary", use_container_width=True):
        if not url.strip(): st.warning("Enter a URL."); return
        if not url.startswith("http"): url = "https://" + url

        with st.spinner("Scraping and analyzing..."):
            result = run_audit_pipeline(url)

        audit = result.get("audit", {})
        score = audit.get("conversion_score", 0)
        st.divider()
        cls = "score-pass" if score >= 70 else "score-warn" if score >= 40 else "score-fail"
        st.markdown(f'<h2 class="{cls}">{score}/100</h2>', unsafe_allow_html=True)
        st.caption("Conversion Score")

        for d in ["headline_strength", "cta_quality", "offer_strength", "trust_and_proof", "positioning", "emotional_impact"]:
            v = audit.get(d, 0)
            c1, c2 = st.columns([3, 5])
            c1.caption(d.replace("_", " ").title())
            c2.progress(min(float(v)/10, 1.0), text=f"{v}/10")

        st.divider()
        st.subheader("Prioritized Fixes")
        for f in audit.get("prioritized_fixes", [])[:8]:
            sev = "CRITICAL" if f.get("rank",9) <= 2 else "HIGH" if f.get("rank",9) <= 4 else "MED"
            with st.expander(f"#{f.get('rank','?')} [{sev}] {f.get('problem','')[:70]}..."):
                st.write(f"**Problem:** {f.get('problem','')}")
                st.write(f"**Fix:** {f.get('fix','')}")
                st.caption(f"Impact: {f.get('impact','')}")

        st.subheader("Rewrites")
        c1, c2 = st.columns(2)
        with c1:
            for h in audit.get("rewritten_headlines", []): st.info(h)
        with c2:
            for c in audit.get("rewritten_ctas", []): st.success(c)

        save_audit(url=url, score=float(score), fixes=audit.get("prioritized_fixes", []))
