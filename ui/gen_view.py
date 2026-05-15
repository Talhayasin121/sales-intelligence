import streamlit as st
import json
from app.pipeline.unified_pipeline import run_unified_pipeline
from app.memory.session import save_rewrite


def show_gen_tab(category: str, style: str, industry: str):
    input_mode = st.radio("Input mode", ["Structured Form", "Free Prompt"], horizontal=True, label_visibility="collapsed")

    prompt_mode = (input_mode == "Free Prompt")
    custom_prompt = ""
    offer = audience = pain_points = desired_outcome = key_benefits = differentiation = price = extra_context = ""
    personalization = False
    recipient_info = ""

    if prompt_mode:
        custom_prompt = st.text_area(
            "Describe what you need",
            placeholder="e.g. Write a cold email to solar homeowners in California who have $300+ electric bills. Offer a free savings calculator. Sound like Alex Hormozi — direct, no fluff, ROI-driven. Subject line should feel personal.",
            height=140,
            label_visibility="collapsed",
        )
    else:
        col1, col2 = st.columns(2)
        with col1:
            offer = st.text_input("What are you offering?", placeholder="e.g. Free solar savings audit — see your exact savings in 2 minutes")
            audience = st.text_input("Target audience", placeholder="e.g. California homeowners with $200+/mo electric bills")
        with col2:
            pain_points = st.text_input("Pain points", placeholder="e.g. Rising bills, blackouts, guilt about environment")
            desired_outcome = st.text_input("Desired outcome", placeholder="e.g. $0 electric bill, energy independence")

        with st.expander("Advanced", expanded=False):
            c3, c4 = st.columns(2)
            with c3:
                key_benefits = st.text_input("Key benefits", placeholder="e.g. Save $2,400/yr, 25-yr warranty, install in 48hrs")
                differentiation = st.text_input("What makes you different?", placeholder="e.g. Only 5-star rated installer in LA (300+ reviews)")
            with c4:
                price = st.text_input("Price", placeholder="e.g. $0 down, $99/mo")
                extra_context = st.text_input("Extra context", placeholder="e.g. 48-hour flash sale")

            personalization = st.checkbox("Enable personalization tags", value=True)
            if personalization:
                recipient_info = st.text_input("Personalization fields", placeholder="e.g. first_name, company, role")

    if st.button("Generate", type="primary", use_container_width=True):
        if prompt_mode and not custom_prompt.strip():
            st.warning("Describe what you need.")
            return
        if not prompt_mode and not offer.strip():
            st.warning("Enter at least what you're offering.")
            return

        with st.spinner(f"Writing as {style.title()}..."):
            result = run_unified_pipeline(
                style=style,
                category=category,
                prompt_mode=prompt_mode,
                custom_prompt=custom_prompt,
                offer=offer,
                audience=audience,
                industry=industry,
                pain_points=pain_points,
                desired_outcome=desired_outcome,
                key_benefits=key_benefits,
                differentiation=differentiation,
                price=price,
                personalization=personalization,
                recipient_info=recipient_info,
                extra_context=extra_context,
            )

        rewrite = result.get("rewrite", {})
        score = result.get("score", {})
        passed = score.get("passed", False)
        score_val = score.get("total_score", 0)

        headline = rewrite.get("headline_or_subject", "")
        body = rewrite.get("body", "")
        cta = rewrite.get("cta", "")
        full = f"{headline}\n\n{body}\n\n{cta}"

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

        c1, c2, c3 = st.columns([2, 1, 3])
        with c1:
            cls = "score-pass" if score_val >= 70 else "score-warn" if score_val >= 40 else "score-fail"
            st.markdown(f'<p class="{cls}">{score_val}/100</p>', unsafe_allow_html=True)
        with c2:
            st.caption(f"Style: {style.title()}")
            st.caption(f"Category: {category.replace('_',' ').title()}")
        with c3:
            framework = rewrite.get("framework_used", "")
            if rewrite.get("why_this_works"):
                st.caption(f"{rewrite['why_this_works']}")

        st.markdown("### Generated Copy")
        st.markdown(f'<div class="output-box">{full}</div>', unsafe_allow_html=True)

        with st.expander("Score Details", expanded=False):
            penalties = score.get("penalties", [])
            if penalties:
                st.error(f"{len(penalties)} penalties found")
                for p in penalties:
                    st.caption(f"• {p.get('type','')} (-{p.get('deduction',0)}): _{p.get('text','')}_")
            else:
                st.success("Zero penalties — clean copy")

            dims = [
                ("hook_power", "Hook Power"), ("specificity", "Specificity"),
                ("conversational_tone", "Conversational"), ("clarity", "Clarity"),
                ("objection_handling", "Objections"), ("cta_quality", "CTA"),
            ]
            for k, label in dims:
                v = score.get(k, 0)
                c1, c2 = st.columns([3, 5])
                c1.caption(label)
                c2.progress(min(float(v)/10, 1.0), text=f"{v}/10")

            fix = score.get("fix_instructions", "")
            if fix:
                st.info(f"Fix notes: {fix}")

        save_rewrite(original="[Generated]", rewritten=full, score=float(score_val), copy_type=category)
