"""Shared layout components: CSS injection, futuristic sidebar, and footer."""

from __future__ import annotations

import streamlit as st

from assets.illustrations import get_brand_logo_svg, get_dna_helix_svg, get_icon_svg
from utils.constants import NAV_ITEMS, PROJECT_NAME, STYLES_PATH


def load_custom_css() -> None:
    """Inject the MedPredict AI CSS stylesheet into the Streamlit page."""
    if STYLES_PATH.exists():
        css = STYLES_PATH.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def render_sidebar(pages_map: dict, active_key: str) -> None:
    """Render the custom MedPredict AI navigation sidebar."""
    with st.sidebar:
        logo_svg = get_brand_logo_svg()
        st.markdown(
            f'<div class="mp-brand">'
            f'<div class="mp-brand-logo">{logo_svg}</div>'
            f'<div class="mp-brand-title">{PROJECT_NAME}</div>'
            f'<div class="mp-brand-sub">Insurance Cost Estimator</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

        for item in NAV_ITEMS:
            key = item["key"]
            is_active = key == active_key
            btn_type = "primary" if is_active else "secondary"
            label = f"{item['icon']}  {item['label']}"
            if st.button(
                label,
                key=f"nav_{key}",
                type=btn_type,
                width="stretch",
            ):
                if not is_active:
                    st.switch_page(pages_map[key])

        dna_svg = get_dna_helix_svg()
        cpu_icon = get_icon_svg("cpu", size=22)
        st.markdown(
            f'<div class="mp-sidebar-dna">{dna_svg}</div>'
            f'<div class="mp-ml-badge">'
            f'<div>{cpu_icon}</div>'
            f'<div class="mp-ml-badge-text">'
            f'<span class="mp-ml-badge-label">Powered by</span>'
            f'<span class="mp-ml-badge-value">Machine Learning</span>'
            f"</div>"
            f"</div>",
            unsafe_allow_html=True,
        )


def render_footer() -> None:
    """Render consistent footer across all pages."""
    st.markdown(
        '<div class="mp-footer">'
        '<div><strong>MedPredict AI</strong> &middot; Intelligent Predictions. Smarter Healthcare Decisions.</div>'
        '<div>Gradient Boosting Regression &middot; MedPredict AI</div>'
        "</div>",
        unsafe_allow_html=True,
    )
