"""Contact and project information page for MedPredict AI."""

from __future__ import annotations

import streamlit as st

from assets.illustrations import get_icon_svg
from components.layout import render_footer


def render_contact() -> None:
    """Render project overview, technologies used, and developer contact details."""
    st.markdown(
        '<div class="mp-fixed-page"></div>'
        '<div class="mp-pill" style="margin-bottom:0.4rem;">&#10022; Developer &amp; Project Info</div>'
        '<h1 class="mp-page-title" style="margin-bottom:0.2rem;">Project <span class="mp-gradient-text">Contact &amp; Credits</span></h1>'
        '<p class="mp-page-subtitle" style="margin-bottom:0.75rem;">'
        "Overview of the MedPredict AI platform, core technology stack, and developer contact details."
        "</p>",
        unsafe_allow_html=True,
    )

    user_icon = get_icon_svg("user", size=22)
    shield_icon = get_icon_svg("shield", size=22)
    mail_icon = get_icon_svg("mail", size=22)
    cpu_icon = get_icon_svg("cpu", size=22)

    st.markdown(
        f'<div class="mp-grid-2" style="margin-bottom:1rem;">'
        f'<div class="mp-glass-card mp-glass-card-cyan">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{shield_icon}</div>'
        f"<div>"
        f'<h2 class="mp-card-title">Project Overview</h2>'
        f'<p class="mp-card-subtitle">MedPredict AI &mdash; Medical Insurance Cost Prediction</p>'
        f"</div>"
        f"</div>"
        f'<p style="color:#B7C6E5;font-size:0.92rem;line-height:1.65;margin:0;">'
        "An AI-powered healthcare cost estimation platform that predicts annual medical insurance charges "
        "using a trained Gradient Boosting Regression pipeline based on age, sex, BMI, dependents, smoking "
        "status, and residential region."
        "</p>"
        f"</div>"
        f'<div class="mp-glass-card mp-glass-card-purple">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{cpu_icon}</div>'
        f"<div>"
        f'<h2 class="mp-card-title">Technologies Used</h2>'
        f'<p class="mp-card-subtitle">End-to-end Python ML &amp; UI stack</p>'
        f"</div>"
        f"</div>"
        f'<div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin-top:0.25rem;">'
        f'<span class="mp-pill" style="margin-bottom:0;">Python 3.12</span>'
        f'<span class="mp-pill" style="margin-bottom:0;">Streamlit</span>'
        f'<span class="mp-pill" style="margin-bottom:0;">Scikit-learn 1.6.1</span>'
        f'<span class="mp-pill" style="margin-bottom:0;">Gradient Boosting</span>'
        f'<span class="mp-pill" style="margin-bottom:0;">Pandas &amp; NumPy</span>'
        f'<span class="mp-pill" style="margin-bottom:0;">Plotly</span>'
        f'<span class="mp-pill" style="margin-bottom:0;">Joblib</span>'
        f"</div>"
        f"</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="mp-grid-3">'
        f'<div class="mp-glass-card">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{user_icon}</div>'
        f'<div><h3 class="mp-card-title" style="font-size:1.1rem;">Developer Information</h3></div>'
        f"</div>"
        f'<div style="display:flex;flex-direction:column;gap:0.55rem;font-size:0.9rem;color:#B7C6E5;">'
        f'<div><strong style="color:#F5F7FF;">Name:</strong> Girubakharan V</div>'
        f'<div><strong style="color:#F5F7FF;">Role:</strong> ML Engineer &amp; B.Tech 3rd Year Student</div>'
        f'<div><strong style="color:#F5F7FF;">Email:</strong> <a href="mailto:girubakharanv@gamil.com" style="color:#00D9FF;text-decoration:none;">girubakharanv@gamil.com</a></div>'
        f"</div>"
        f"</div>"
        f'<div class="mp-glass-card">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{mail_icon}</div>'
        f'<div><h3 class="mp-card-title" style="font-size:1.1rem;">GitHub</h3></div>'
        f"</div>"
        f'<div style="display:flex;flex-direction:column;gap:0.55rem;font-size:0.9rem;color:#B7C6E5;">'
        f'<div><strong style="color:#F5F7FF;">Repository:</strong> <a href="https://github.com/girubakharanv/MedPredict-AI" target="_blank" style="color:#00D9FF;text-decoration:none;word-break:break-all;">https://github.com/girubakharanv/MedPredict-AI</a></div>'
        f'<div><strong style="color:#F5F7FF;">Handle:</strong> <a href="https://github.com/girubakharanv" target="_blank" style="color:#00D9FF;text-decoration:none;">@girubakharanv</a></div>'
        f"</div>"
        f"</div>"
        f'<div class="mp-glass-card">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{shield_icon}</div>'
        f'<div><h3 class="mp-card-title" style="font-size:1.1rem;">LinkedIn</h3></div>'
        f"</div>"
        f'<div style="display:flex;flex-direction:column;gap:0.55rem;font-size:0.9rem;color:#B7C6E5;">'
        f'<div><strong style="color:#F5F7FF;">Profile:</strong> <a href="https://www.linkedin.com/in/girubakharanv/" target="_blank" style="color:#00D9FF;text-decoration:none;word-break:break-all;">https://www.linkedin.com/in/girubakharanv/</a></div>'
        f'<div><strong style="color:#F5F7FF;">Headline:</strong> B.Tech 3rd Year | Aspiring ML Engineer &amp; Data Science Enthusiast</div>'
        f"</div>"
        f"</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    render_footer()


render_contact()
