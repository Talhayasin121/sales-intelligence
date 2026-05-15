import streamlit as st
from app.agents.subject_line import SubjectLineAgent
from app.pipeline.base import run_agent


def show_subject_tab():
    c1, c2 = st.columns(2)
    with c1: topic = st.text_input("Email topic", placeholder="e.g. Invitation to free solar savings audit")
    with c2: audience = st.text_input("Who is this for?", placeholder="e.g. Homeowners, $200+ bills")
    body_context = st.text_area("What's the email about? (optional)", placeholder="e.g. We're offering a free personalized report showing exact solar savings...", height=80)

    if st.button("Generate Subject Lines", type="primary", use_container_width=True):
        if not topic.strip(): st.warning("Enter topic."); return
        with st.spinner("Generating..."):
            agent = SubjectLineAgent()
            result = run_agent(agent, {"topic": topic, "audience": audience, "body_context": body_context})

        top = result.get("top_pick", "")
        if top:
            st.success(f"Best: **{top}**")
            st.caption(result.get("why_top_pick_works", ""))
            st.metric("Predicted Open Rate", result.get("open_rate_prediction", "N/A"))

        st.divider()
        for i, line in enumerate(result.get("subject_lines", []), 1):
            st.code(f"{i}. {line}", language=None)
