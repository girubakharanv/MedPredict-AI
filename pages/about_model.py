"""About Model page for MedPredict AI with live evaluation metrics and architecture details."""

from __future__ import annotations

import streamlit as st

from assets.illustrations import get_icon_svg
from components.layout import render_footer
from utils.ml_pipeline import compute_model_evaluation_metrics


def render_about_model() -> None:
    """Render ML explanation, feature engineering, preprocessing, workflow, and computed metrics."""
    st.markdown(
        '<div class="mp-pill">&#10022; Machine Learning Architecture</div>'
        '<h1 class="mp-page-title">About the <span class="mp-gradient-text">Prediction Model</span></h1>'
        '<p class="mp-page-subtitle">'
        "Complete technical overview of the Gradient Boosting Regression pipeline, preprocessing transformations, "
        "inference workflow, and test-set evaluation metrics."
        "</p>",
        unsafe_allow_html=True,
    )

    # 1. What is Regression
    target_icon = get_icon_svg("target", size=22)
    st.markdown(
        f'<div class="mp-glass-card">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{target_icon}</div>'
        f'<div><h2 class="mp-card-title">What is Regression?</h2></div>'
        f"</div>"
        f'<p style="color:#B7C6E5;font-size:0.92rem;line-height:1.65;margin:0;">'
        "Regression is a supervised machine learning technique used to predict a continuous numerical quantity "
        "from observed input features. In medical insurance underwriting, regression learns non-linear "
        "relationships between demographic, lifestyle, and clinical factors to estimate annual healthcare charges "
        "in US dollars rather than discrete categories."
        "</p>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:1.15rem;"></div>', unsafe_allow_html=True)

    # 2. Input Features, Feature Engineering, Preprocessing & Training Overview
    bolt_icon = get_icon_svg("bolt", size=22)
    st.markdown(
        f'<div class="mp-glass-card mp-glass-card-purple">'
        f'<div class="mp-card-header">'
        f'<div class="mp-card-icon-badge">{bolt_icon}</div>'
        f"<div>"
        f'<h2 class="mp-card-title">Features, Engineering, Preprocessing &amp; Training</h2>'
        f'<p class="mp-card-subtitle">Exact transformations preserved from the original training notebook</p>'
        f"</div>"
        f"</div>"
        f'<div class="mp-grid-2">'
        f'<div class="mp-stat-card">'
        f'<div class="mp-stat-label">Input Features (6 Raw Predictors)</div>'
        f'<div class="mp-stat-value" style="font-size:1.05rem;">age, sex, bmi, children, smoker, region</div>'
        f'<div class="mp-stat-meta">Validated against dataset ranges (age 18–64, bmi 15–55, children 0–5)</div>'
        f"</div>"
        f'<div class="mp-stat-card">'
        f'<div class="mp-stat-label">Feature Engineering (2 Derived Columns)</div>'
        f'<div class="mp-stat-value" style="font-size:1.05rem;">is_obese &amp; age_group</div>'
        f'<div class="mp-stat-meta">is_obese = int(bmi &gt; 30); age_group = pd.cut([0, 18, 30, 50, 100])</div>'
        f"</div>"
        f'<div class="mp-stat-card">'
        f'<div class="mp-stat-label">Pipeline Preprocessing (ColumnTransformer)</div>'
        f'<div class="mp-stat-value" style="font-size:1.05rem;">Imputer + StandardScaler + OneHotEncoder</div>'
        f'<div class="mp-stat-meta">Numeric: median + StandardScaler | Categorical: mode + OneHotEncoder</div>'
        f"</div>"
        f'<div class="mp-stat-card">'
        f'<div class="mp-stat-label">Training &amp; Target Scaling Overview</div>'
        f'<div class="mp-stat-value" style="font-size:1.05rem;">1,337 Deduplicated Rows (80/20 Split)</div>'
        f'<div class="mp-stat-meta">Target charges standardized via charges_scaler.pkl (random_state=42)</div>'
        f"</div>"
        f"</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:1.15rem;"></div>', unsafe_allow_html=True)

    # 3. Prediction Workflow Visualization
    workflow_steps = [
        ("1", "Customer Details", "Collect age, sex, BMI, children, smoker, and region inputs."),
        ("2", "Input Validation", "Verify numeric bounds and dataset category compliance."),
        ("3", "Feature Engineering", "Compute is_obese and age_group in exact column order."),
        ("4", "Preprocessing", "Apply ColumnTransformer scaling and one-hot encoding."),
        ("5", "Gradient Boosting Regression", "Generate standardized prediction via trained ensemble."),
        ("6", "Predicted Insurance Cost", "Inverse-transform via charges_scaler.pkl to USD."),
    ]
    flow_nodes = []
    for idx, (num, title, desc) in enumerate(workflow_steps):
        arrow_html = (
            '<div style="text-align:center;color:#00D9FF;font-size:1.1rem;font-weight:700;margin:0.15rem 0;">&darr;</div>'
            if idx < len(workflow_steps) - 1
            else ""
        )
        flow_nodes.append(
            f'<div class="mp-workflow-step" style="display:flex;align-items:center;justify-content:space-between;gap:1rem;">'
            f'<div style="display:flex;align-items:center;gap:0.85rem;">'
            f'<div class="mp-step-num" style="margin-bottom:0;">{num}</div>'
            f'<div>'
            f'<div style="font-weight:700;color:#F5F7FF;font-size:0.96rem;">{title}</div>'
            f'<div style="font-size:0.82rem;color:#B7C6E5;">{desc}</div>'
            f"</div>"
            f"</div>"
            f"</div>"
            f"{arrow_html}"
        )

    st.markdown(
        f'<div class="mp-glass-card">'
        f'<h2 class="mp-card-title" style="margin-bottom:0.25rem;">Prediction Workflow</h2>'
        f'<p class="mp-card-subtitle" style="margin-bottom:1rem;">End-to-end execution path from user input to estimated USD charge</p>'
        f'<div style="display:flex;flex-direction:column;gap:0.25rem;max-width:760px;margin:0 auto;">'
        f'{"".join(flow_nodes)}'
        f"</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:1.15rem;"></div>', unsafe_allow_html=True)

    # 4. Actual Computed Evaluation Metrics
    try:
        metrics = compute_model_evaluation_metrics()
        metric_items = [
            (
                "R² Score",
                f"{metrics['r2']:.4f}",
                f"{metrics['r2'] * 100:.2f}% variance explained on {metrics['test_samples']} test records",
            ),
            (
                "MAE",
                f"{metrics['mae_scaled']:.4f}",
                f"Scaled test MAE | ${metrics['mae_usd']:,.2f} USD average absolute error",
            ),
            (
                "MSE",
                f"{metrics['mse_scaled']:.4f}",
                "Mean Squared Error on standardized test target",
            ),
            (
                "RMSE",
                f"{metrics['rmse_scaled']:.4f}",
                f"Scaled test RMSE | ${metrics['rmse_usd']:,.2f} USD root mean squared error",
            ),
        ]
        metric_cards = []
        for label, value, note in metric_items:
            metric_cards.append(
                f'<div class="mp-stat-card">'
                f'<div class="mp-stat-label">{label}</div>'
                f'<div class="mp-stat-value" style="color:#00D9FF;">{value}</div>'
                f'<div style="font-size:0.78rem;color:#B7C6E5;margin-top:0.35rem;line-height:1.45;">{note}</div>'
                f"</div>"
            )

        st.markdown(
            f'<div class="mp-glass-card mp-glass-card-cyan">'
            f'<h2 class="mp-card-title" style="margin-bottom:0.25rem;">Model Evaluation Metrics</h2>'
            f'<p class="mp-card-subtitle">'
            f'Calculated directly on the held-out 20% test split ({metrics["test_samples"]} samples, random_state=42) '
            f"using the preserved trained model and target scaler."
            "</p>"
            f'<div class="mp-grid-4" style="margin-top:0.9rem;">{"".join(metric_cards)}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
    except Exception as exc:
        st.error(f"Unable to compute model evaluation metrics: {exc}")

    render_footer()


render_about_model()
