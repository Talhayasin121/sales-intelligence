import streamlit as st
from app.agents.cta_generator import CTAGeneratorAgent
from app.pipeline.base import run_agent


def show_cta_tab():
    c1, c2 = st.columns(2)
    with c1: offer = st.text_input("What's the offer?", placeholder="e.g. Free solar savings audit")
    with c2: audience = st.text_input("Target audience", placeholder="e.g. California homeowners")
    action = st.selectbox("Desired action", ["schedule a call", "get a free audit", "download a resource", "sign up", "make a purchase", "book a demo", "join a waitlist"])
    medium = st.selectbox("Medium", ["email", "landing page", "ad", "button"])

    if st.button("Generate CTAs", type="primary", use_container_width=True):
        if not offer.strip(): st.warning("Enter offer."); return
        with st.spinner("Generating..."):
            agent = CTAGeneratorAgent()
            result = run_agent(agent, {"offer": offer, "audience": audience, "desired_action": action, "medium": medium})

        top = result.get("top_pick", "")
        if top:
            st.success(f"Best: **{top}**")
            st.caption(result.get("why_top_pick_works", ""))

        st.divider()
        bt = result.get("cta_by_type", {})
        labels = {"micro_commitment":"Micro-Commitment","benefit_driven":"Benefit-Driven","curiosity":"Curiosity","urgency":"Urgency","risk_reversal":"Risk Reversal","directive":"Direct","assumptive":"Assumptive","social_proof":"Social Proof"}
        for k, label in labels.items():
            val = bt.get(k, "")
            if val: st.caption(f"**{label}:** {val}")

        st.divider()
        for i, opt in enumerate(result.get("cta_options", []), 1):
            st.code(f"{i}. {opt}", language=None)
