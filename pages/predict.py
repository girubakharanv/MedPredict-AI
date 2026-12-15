"""Predict page for MedPredict AI with live Gradient Boosting Regression inference."""

from __future__ import annotations

import streamlit as st

from assets.illustrations import get_heart_pulse_svg, get_icon_svg
from components.layout import render_footer
from utils.constants import NUMERIC_BOUNDS, REGION_OPTIONS, SEX_OPTIONS, SMOKER_OPTIONS
from utils.data_loader import init_customer_session_state, reset_customer_session_state
from utils.ml_pipeline import predict_insurance_cost


def render_predict() -> None:
    """Render the Customer Details form and live ML Prediction Result card."""
    init_customer_session_state()
    current = st.session_state["customer_inputs"]

    st.markdown(
        '<div class="mp-fixed-page"></div>'
        '<div class="mp-pill" style="margin-bottom:0.4rem;">&#10022; Interactive Estimator</div>'
        '<h1 class="mp-page-title" style="margin-bottom:0.2rem;">Medical Insurance <span class="mp-gradient-text">Cost Estimator</span></h1>'
        '<p class="mp-page-subtitle" style="margin-bottom:0.75rem;">'
        "Enter demographic, health, and lifestyle details below to compute an estimated annual medical insurance charge."
        "</p>",
        unsafe_allow_html=True,
    )

    left_col, right_col = st.columns([1.05, 1.0], gap="large")

    with left_col:
        with st.form("customer_details_form", clear_on_submit=False):
            user_icon = get_icon_svg("user", size=22)
            st.markdown(
                f'<div class="mp-card-header">'
                f'<div class="mp-card-icon-badge">{user_icon}</div>'
                f"<div>"
                f'<h2 class="mp-card-title">Enter Customer Details</h2>'
                f'<p class="mp-card-subtitle">Provide the following information to generate an estimated insurance cost.</p>'
                f"</div>"
                f"</div>",
                unsafe_allow_html=True,
            )

            f_col1, f_col2 = st.columns(2, gap="medium")

            with f_col1:
                age = st.number_input(
                    "Age",
                    min_value=NUMERIC_BOUNDS["age"]["min"],
                    max_value=NUMERIC_BOUNDS["age"]["max"],
                    value=int(current["age"]),
                    step=NUMERIC_BOUNDS["age"]["step"],
                    key="input_age",
                )
                sex = st.selectbox(
                    "Sex",
                    options=SEX_OPTIONS,
                    index=SEX_OPTIONS.index(current["sex"]),
                    format_func=str.title,
                    key="input_sex",
                )
                bmi = st.number_input(
                    "BMI (Body Mass Index)",
                    min_value=NUMERIC_BOUNDS["bmi"]["min"],
                    max_value=NUMERIC_BOUNDS["bmi"]["max"],
                    value=float(current["bmi"]),
                    step=NUMERIC_BOUNDS["bmi"]["step"],
                    format="%.2f",
                    key="input_bmi",
                )

            with f_col2:
                children = st.number_input(
                    "Number of Children",
                    min_value=NUMERIC_BOUNDS["children"]["min"],
                    max_value=NUMERIC_BOUNDS["children"]["max"],
                    value=int(current["children"]),
                    step=NUMERIC_BOUNDS["children"]["step"],
                    key="input_children",
                )
                smoker = st.selectbox(
                    "Smoker",
                    options=SMOKER_OPTIONS,
                    index=SMOKER_OPTIONS.index(current["smoker"]),
                    format_func=str.title,
                    key="input_smoker",
                )
                region = st.selectbox(
                    "Region",
                    options=REGION_OPTIONS,
                    index=REGION_OPTIONS.index(current["region"]),
                    format_func=str.title,
                    key="input_region",
                )

            st.markdown('<div style="height:0.55rem;"></div>', unsafe_allow_html=True)
            submitted = st.form_submit_button(
                "✦ Predict Insurance Cost →",
                type="primary",
                width="stretch",
            )

            if submitted:
                raw_inputs = {
                    "age": age,
                    "children": children,
                    "sex": sex,
                    "smoker": smoker,
                    "bmi": bmi,
                    "region": region,
                }
                try:
                    result = predict_insurance_cost(raw_inputs)
                    st.session_state["customer_inputs"] = result["inputs"]
                    st.session_state["prediction_result"] = result
                    st.session_state["prediction_error"] = None
                    current = result["inputs"]
                except FileNotFoundError as exc:
                    st.session_state["prediction_result"] = None
                    st.session_state["prediction_error"] = str(exc)
                except ValueError as exc:
                    st.session_state["prediction_result"] = None
                    st.session_state["prediction_error"] = f"Input validation error: {exc}"
                except Exception as exc:
                    st.session_state["prediction_result"] = None
                    st.session_state["prediction_error"] = f"Prediction failed: {exc}"

        if st.button("Reset Form & Prediction", key="reset_predict_btn", type="secondary", width="stretch"):
            reset_customer_session_state()
            st.rerun()

    with right_col:
        money_icon = get_icon_svg("money", size=22)
        info_icon = get_icon_svg("info", size=18)
        heart_svg = get_heart_pulse_svg()
        pred_result = st.session_state.get("prediction_result")
        pred_error = st.session_state.get("prediction_error")

        if pred_result is not None:
            predicted_cost = pred_result["predicted_cost"]
            status_text = "Prediction Generated &bull; Gradient Boosting Regression"
            amount_display = f"$ {predicted_cost:,.2f}"
            info_msg = (
                "Estimated annual insurance cost generated using the trained Gradient Boosting "
                "Regression model. This figure is an ML estimate for informational use, not an official insurance quotation."
            )
        else:
            status_text = "Ready for Estimation &bull; Submit Form to Predict"
            amount_display = "$ &mdash; , &mdash; . &mdash;"
            info_msg = (
                "Click 'Predict Insurance Cost' to generate an estimated cost using the trained Gradient "
                "Boosting Regression model. Outputs represent estimated insurance costs, not actual insurance quotations."
            )

        st.markdown(
            f'<div class="mp-result-card">'
            f'<div class="mp-card-header" style="margin-bottom:0.45rem;">'
            f'<div class="mp-card-icon-badge">{money_icon}</div>'
            f'<div><h2 class="mp-card-title">Predicted Medical Insurance Cost</h2></div>'
            f"</div>"
            f'<div class="mp-result-status-pill">{status_text}</div>'
            f'<div class="mp-result-body">'
            f"<div>"
            f'<div class="mp-result-amount">{amount_display}</div>'
            f'<div style="font-size:0.82rem;color:#B7C6E5;margin-top:0.35rem;">'
            f"Estimated Annual Insurance Cost (USD &mdash; Not an Insurance Quotation)"
            f"</div>"
            f"</div>"
            f'<div style="flex-shrink:0;">{heart_svg}</div>'
            f"</div>"
            f'<div class="mp-info-banner">'
            f'<div style="flex-shrink:0;display:flex;">{info_icon}</div>'
            f"<div>{info_msg}</div>"
            f"</div>"
            f"</div>",
            unsafe_allow_html=True,
        )

        if pred_error:
            st.error(pred_error)

    render_footer()


render_predict()
