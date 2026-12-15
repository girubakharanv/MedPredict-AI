"""Home page for MedPredict AI."""

from __future__ import annotations

import streamlit as st

from assets.illustrations import get_hero_illustration_svg, get_icon_svg
from components.layout import render_footer
from utils.ml_pipeline import compute_model_evaluation_metrics


def render_home() -> None:
    """Render the MedPredict AI landing dashboard."""
    hero_left, hero_right = st.columns([1.08, 1.0], gap="large", vertical_alignment="center")

    with hero_left:
        st.markdown(
            '<div class="mp-pill">&#10022; AI-Powered Healthcare Prediction</div>'
            '<h1 class="mp-hero-title">'
            'Medical Insurance<br>'
            '<span class="mp-gradient-text">Cost Prediction</span>'
            "</h1>"
            '<p class="mp-hero-subtitle">'
            "Estimate your medical insurance charges using Machine Learning based on key "
            "health, lifestyle and demographic factors."
            "</p>",
            unsafe_allow_html=True,
        )

        cta_col, _ = st.columns([0.62, 0.38])
        with cta_col:
            if st.button("Start Prediction →", key="hero_start_btn", type="primary", width="stretch"):
                pages_map = st.session_state.get("pages_map", {})
                if "predict" in pages_map:
                    st.switch_page(pages_map["predict"])
                else:
                    st.switch_page("pages/predict.py")

    with hero_right:
        st.markdown(get_hero_illustration_svg(), unsafe_allow_html=True)

    try:
        metrics = compute_model_evaluation_metrics()
        model_info_desc = (
            f"Achieves {metrics['r2'] * 100:.2f}% R² accuracy and ${metrics['mae_usd']:,.2f} MAE "
            f"on {metrics['test_samples']} held-out test records."
        )
    except Exception:
        model_info_desc = (
            "End-to-end Scikit-learn pipeline with automated scaling, encoding, and "
            "Gradient Boosting regression."
        )

    features = [
        (
            "bolt",
            "Instant Prediction",
            "Get estimated insurance costs within seconds through a streamlined workflow.",
        ),
        (
            "target",
            "ML Powered",
            "Predictions using a trained Gradient Boosting model calibrated on real insurance data.",
        ),
        (
            "chart",
            "High Model Accuracy",
            model_info_desc,
        ),
        (
            "shield",
            "User-Friendly",
            "Simple and intuitive experience designed for clarity across desktop and mobile.",
        ),
    ]

    cards_html = ['<div class="mp-feature-grid">']
    for icon_name, title, desc in features:
        icon_svg = get_icon_svg(icon_name, size=22)
        cards_html.append(
            f'<div class="mp-feature-card">'
            f'<div class="mp-feature-icon">{icon_svg}</div>'
            f'<h3 class="mp-feature-title">{title}</h3>'
            f'<p class="mp-feature-desc">{desc}</p>'
            f"</div>"
        )
    cards_html.append("</div>")
    st.markdown("".join(cards_html), unsafe_allow_html=True)

    render_footer()


render_home()
