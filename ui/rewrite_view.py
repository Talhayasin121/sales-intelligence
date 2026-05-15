import streamlit as st
from app.pipeline.rewrite_pipeline import run_rewrite_pipeline
from app.memory.session import save_rewrite


def show_rewrite_tab():
    col1, col2 = st.columns([3, 1])
    with col1:
        original_text = st.text_area("Paste your copy", height=200, placeholder="Paste anything — cold email, landing page, ad, VSL script...", label_visibility="collapsed")
    with col2:
        copy_type = st.selectbox("Type", ["email", "landing page", "ad", "vsl"])
        business = st.text_input("Business", placeholder="e.g. Solar, SaaS")
        audience = st.text_input("Audience", placeholder="e.g. Homeowners")

    if st.button("Rewrite", type="primary", use_container_width=True):
        if not original_text.strip():
            st.warning("Paste copy to rewrite.")
            return

        with st.spinner("Rewriting..."):
            result = run_rewrite_pipeline(original_text=original_text, copy_type=copy_type, business_type=business, target_audience=audience)

        rewrite = result.get("rewrite", {})
        score = result.get("score", {})
        sc = score.get("total_score", 0)

        st.divider()
        cls = "score-pass" if sc >= 70 else "score-warn" if sc >= 40 else "score-fail"
        st.markdown(f'<p class="{cls}">{sc}/100</p>', unsafe_allow_html=True)

        h, b, c = rewrite.get("headline_or_subject",""), rewrite.get("body",""), rewrite.get("cta","")
        full = f"{h}\n\n{b}\n\n{c}"

        ca, cb = st.columns(2)
        ca.caption("Original"); ca.text_area("", original_text, height=220, key="ro", label_visibility="collapsed")
        cb.caption("Rewritten"); cb.text_area("", full, height=220, key="rr", label_visibility="collapsed")

        if score.get("penalties"):
            with st.expander(f"Penalties ({len(score['penalties'])})", expanded=False):
                for p in score["penalties"]:
                    st.caption(f"• {p.get('type','')} (-{p.get('deduction',0)}): {p.get('text','')}")

        save_rewrite(original=original_text, rewritten=full, score=float(sc), copy_type=copy_type)
