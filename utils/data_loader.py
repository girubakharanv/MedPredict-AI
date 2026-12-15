"""Read-only dataset inspection and customer prediction session-state helpers."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from utils.constants import DATASET_PATH, DEFAULT_CUSTOMER_INPUTS


@st.cache_data(show_spinner=False)
def load_insurance_dataset() -> pd.DataFrame:
    """Load the original medical insurance dataset from disk."""
    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Dataset file not found at '{DATASET_PATH.name}'. "
            "Ensure 'insurance.csv' is present in the project root."
        )
    return pd.read_csv(DATASET_PATH)


def get_dataset_profile() -> dict:
    """Return verified structural metadata from insurance.csv."""
    df = load_insurance_dataset()
    dtypes_df = pd.DataFrame(
        {
            "Column": df.columns,
            "Data Type": [str(dt) for dt in df.dtypes],
            "Non-Null Count": [int(df[col].notna().sum()) for col in df.columns],
            "Missing Values": [int(df[col].isna().sum()) for col in df.columns],
            "Unique Values": [int(df[col].nunique()) for col in df.columns],
        }
    )
    return {
        "df": df,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicates": int(df.duplicated().sum()),
        "missing_total": int(df.isna().sum().sum()),
        "dtypes_table": dtypes_df,
        "describe_table": df.describe().round(2),
    }


def init_customer_session_state() -> None:
    """Ensure session state contains default customer inputs and prediction state."""
    if "customer_inputs" not in st.session_state:
        st.session_state["customer_inputs"] = DEFAULT_CUSTOMER_INPUTS.copy()
    if "prediction_result" not in st.session_state:
        st.session_state["prediction_result"] = None
    if "prediction_error" not in st.session_state:
        st.session_state["prediction_error"] = None


def reset_customer_session_state() -> None:
    """Clear the active prediction and restore default form values."""
    st.session_state["customer_inputs"] = DEFAULT_CUSTOMER_INPUTS.copy()
    st.session_state["prediction_result"] = None
    st.session_state["prediction_error"] = None
    # Clear widget keys so Streamlit number_input / selectbox widgets rebind to defaults
    for key in ("input_age", "input_children", "input_sex", "input_smoker", "input_bmi", "input_region"):
        if key in st.session_state:
            del st.session_state[key]
