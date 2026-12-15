"""Dataset explorer page for MedPredict AI."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from assets.illustrations import get_icon_svg
from components.layout import render_footer
from utils.constants import DATASET_PATH, FEATURE_DESCRIPTIONS
from utils.data_loader import get_dataset_profile


def render_dataset() -> None:
    """Render actual dataset dimensions, schema, summary statistics, preview, and download."""
    st.markdown(
        '<div class="mp-pill">&#10022; Source Data Profile</div>'
        '<h1 class="mp-page-title">Medical Insurance <span class="mp-gradient-text">Dataset</span></h1>'
        '<p class="mp-page-subtitle">'
        "Live inspection of <code>insurance.csv</code>: dimensions, column definitions, data types, "
        "missing-value audit, summary statistics, and record preview."
        "</p>",
        unsafe_allow_html=True,
    )

    try:
        profile = get_dataset_profile()
    except Exception as exc:
        st.error(f"Unable to load insurance.csv: {exc}")
        render_footer()
        return

    df = profile["df"]

    # Dataset Description & Dimensions
    db_icon = get_icon_svg("database", size=22)
    st.markdown(
        f'<div class="mp-glass-card">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{db_icon}</div>'
        f"<div>"
        f'<h2 class="mp-card-title">Dataset Description &amp; Dimensions</h2>'
        f'<p class="mp-card-subtitle">'
        "Personal medical insurance cost records combining demographic, lifestyle, and regional attributes."
        "</p>"
        f"</div>"
        f"</div>"
        f'<div class="mp-grid-4">'
        f'<div class="mp-stat-card"><div class="mp-stat-label">Number of Rows</div>'
        f'<div class="mp-stat-value">{profile["rows"]:,}</div>'
        f'<div class="mp-stat-meta">Raw records in CSV</div></div>'
        f'<div class="mp-stat-card"><div class="mp-stat-label">Number of Columns</div>'
        f'<div class="mp-stat-value">{profile["columns"]}</div>'
        f'<div class="mp-stat-meta">6 predictors + 1 target</div></div>'
        f'<div class="mp-stat-card"><div class="mp-stat-label">Missing Values</div>'
        f'<div class="mp-stat-value">{profile["missing_total"]}</div>'
        f'<div class="mp-stat-meta">Zero null values detected</div></div>'
        f'<div class="mp-stat-card"><div class="mp-stat-label">Duplicate Rows</div>'
        f'<div class="mp-stat-value">{profile["duplicates"]}</div>'
        f'<div class="mp-stat-meta">Dropped prior to training</div></div>'
        f"</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:1.1rem;"></div>', unsafe_allow_html=True)

    # Column Descriptions & Data Types / Missing Values
    col1, col2 = st.columns([1.15, 0.85], gap="large")
    with col1:
        st.markdown(
            '<div class="mp-glass-card" style="margin-bottom:0.65rem;">'
            '<h3 class="mp-card-title" style="font-size:1.1rem;margin-bottom:0.2rem;">Column Descriptions</h3>'
            '<p class="mp-card-subtitle" style="margin-bottom:0;">Input variables and target charge definition</p>'
            "</div>",
            unsafe_allow_html=True,
        )
        feat_df = pd.DataFrame(FEATURE_DESCRIPTIONS).rename(
            columns={
                "feature": "Feature",
                "type": "Category / Type",
                "range": "Valid Range / Values",
                "description": "Description",
            }
        )
        st.dataframe(feat_df, width="stretch", hide_index=True)

    with col2:
        st.markdown(
            '<div class="mp-glass-card" style="margin-bottom:0.65rem;">'
            '<h3 class="mp-card-title" style="font-size:1.1rem;margin-bottom:0.2rem;">Data Types &amp; Missing Values</h3>'
            '<p class="mp-card-subtitle" style="margin-bottom:0;">Schema audit across all 7 columns</p>'
            "</div>",
            unsafe_allow_html=True,
        )
        st.dataframe(profile["dtypes_table"], width="stretch", hide_index=True)

    st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)

    # Statistical Summary
    st.markdown(
        '<div class="mp-glass-card" style="margin-bottom:0.65rem;">'
        '<h3 class="mp-card-title" style="font-size:1.1rem;margin-bottom:0.2rem;">Statistical Summary</h3>'
        '<p class="mp-card-subtitle" style="margin-bottom:0;">Descriptive statistics for numerical features and charges</p>'
        "</div>",
        unsafe_allow_html=True,
    )
    st.dataframe(profile["describe_table"], width="stretch")

    st.markdown('<div style="height:1rem;"></div>', unsafe_allow_html=True)

    # Dataset Preview & Download
    head_left, head_right = st.columns([0.72, 0.28], vertical_alignment="center")
    with head_left:
        st.markdown(
            '<div class="mp-glass-card" style="margin-bottom:0.65rem;">'
            '<h3 class="mp-card-title" style="font-size:1.1rem;margin-bottom:0.2rem;">Dataset Preview</h3>'
            '<p class="mp-card-subtitle" style="margin-bottom:0;">First 20 records from insurance.csv</p>'
            "</div>",
            unsafe_allow_html=True,
        )
    with head_right:
        if DATASET_PATH.exists():
            csv_bytes = DATASET_PATH.read_bytes()
            st.download_button(
                label="Download Dataset (CSV)",
                data=csv_bytes,
                file_name="insurance.csv",
                mime="text/csv",
                type="primary",
                width="stretch",
            )

    st.dataframe(df.head(20), width="stretch", hide_index=True)

    render_footer()


render_dataset()
