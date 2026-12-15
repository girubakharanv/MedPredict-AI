"""Machine Learning inference, validation, feature engineering, and evaluation utilities."""

from __future__ import annotations

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from utils.constants import (
    DATASET_PATH,
    MODEL_PATH,
    NUMERIC_BOUNDS,
    REGION_OPTIONS,
    SCALER_PATH,
    SEX_OPTIONS,
    SMOKER_OPTIONS,
)


@st.cache_resource(show_spinner=False)
def load_trained_model():
    """Load the preserved Gradient Boosting Regression pipeline from disk."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Trained model artifact not found at '{MODEL_PATH.name}'. "
            "Ensure 'best_regression_model.pkl' is present in the project root."
        )
    return joblib.load(MODEL_PATH)


@st.cache_resource(show_spinner=False)
def load_target_scaler():
    """Load the preserved StandardScaler for target insurance charges."""
    if not SCALER_PATH.exists():
        raise FileNotFoundError(
            f"Target scaler artifact not found at '{SCALER_PATH.name}'. "
            "Ensure 'charges_scaler.pkl' is present in the project root."
        )
    return joblib.load(SCALER_PATH)


def validate_customer_inputs(
    age: int,
    children: int,
    sex: str,
    smoker: str,
    bmi: float,
    region: str,
) -> dict:
    """Validate customer inputs against dataset bounds and allowed categories."""
    age_val = int(age)
    children_val = int(children)
    bmi_val = float(bmi)
    sex_val = str(sex).strip().lower()
    smoker_val = str(smoker).strip().lower()
    region_val = str(region).strip().lower()

    if not (NUMERIC_BOUNDS["age"]["min"] <= age_val <= NUMERIC_BOUNDS["age"]["max"]):
        raise ValueError(
            f"Age must be between {NUMERIC_BOUNDS['age']['min']} and {NUMERIC_BOUNDS['age']['max']}."
        )
    if not (NUMERIC_BOUNDS["children"]["min"] <= children_val <= NUMERIC_BOUNDS["children"]["max"]):
        raise ValueError(
            f"Number of children must be between {NUMERIC_BOUNDS['children']['min']} and {NUMERIC_BOUNDS['children']['max']}."
        )
    if not (NUMERIC_BOUNDS["bmi"]["min"] <= bmi_val <= NUMERIC_BOUNDS["bmi"]["max"]):
        raise ValueError(
            f"BMI must be between {NUMERIC_BOUNDS['bmi']['min']:.1f} and {NUMERIC_BOUNDS['bmi']['max']:.1f}."
        )
    if sex_val not in SEX_OPTIONS:
        raise ValueError(f"Invalid sex '{sex}'. Expected one of {SEX_OPTIONS}.")
    if smoker_val not in SMOKER_OPTIONS:
        raise ValueError(f"Invalid smoker status '{smoker}'. Expected one of {SMOKER_OPTIONS}.")
    if region_val not in REGION_OPTIONS:
        raise ValueError(f"Invalid region '{region}'. Expected one of {REGION_OPTIONS}.")

    return {
        "age": age_val,
        "children": children_val,
        "sex": sex_val,
        "smoker": smoker_val,
        "bmi": round(bmi_val, 2),
        "region": region_val,
    }


def engineer_features(inputs: dict) -> pd.DataFrame:
    """Reproduce exact training-time feature engineering and column ordering."""
    age = int(inputs["age"])
    bmi = float(inputs["bmi"])

    # Exact feature engineering from project.ipynb & original app.py
    is_obese = int(bmi > 30)
    age_group = pd.cut(
        pd.Series([age]),
        bins=[0, 18, 30, 50, 100],
        labels=["Teen", "Young_Adult", "Adult", "Senior"],
    )

    return pd.DataFrame(
        {
            "age": [age],
            "sex": [inputs["sex"]],
            "bmi": [bmi],
            "children": [int(inputs["children"])],
            "smoker": [inputs["smoker"]],
            "region": [inputs["region"]],
            "is_obese": [is_obese],
            "age_group": age_group,
        }
    )


def predict_insurance_cost(inputs: dict) -> dict:
    """Validate inputs, engineer features, run pipeline inference, and inverse-transform to USD."""
    validated = validate_customer_inputs(
        age=inputs["age"],
        children=inputs["children"],
        sex=inputs["sex"],
        smoker=inputs["smoker"],
        bmi=inputs["bmi"],
        region=inputs["region"],
    )
    input_df = engineer_features(validated)

    model = load_trained_model()
    scaler = load_target_scaler()

    prediction_scaled = model.predict(input_df)
    prediction_usd = float(
        scaler.inverse_transform(np.array(prediction_scaled).reshape(-1, 1))[0][0]
    )

    return {
        "inputs": validated,
        "input_df": input_df,
        "scaled_prediction": float(prediction_scaled[0]),
        "predicted_cost": prediction_usd,
    }


@st.cache_data(show_spinner=False)
def compute_model_evaluation_metrics() -> dict:
    """Compute exact test-set metrics using the original notebook split and preserved artifacts."""
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at '{DATASET_PATH.name}'.")

    model = load_trained_model()
    scaler = load_target_scaler()

    df = pd.read_csv(DATASET_PATH).drop_duplicates().copy()
    df["is_obese"] = (df["bmi"] > 30).astype(int)
    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 18, 30, 50, 100],
        labels=["Teen", "Young_Adult", "Adult", "Senior"],
    )

    x = df.drop(columns=["charges"])
    y_scaled = scaler.transform(df[["charges"]]).ravel()

    x_train, x_test, y_train, y_test = train_test_split(
        x, y_scaled, test_size=0.2, random_state=42
    )
    y_pred = model.predict(x_test)

    mse_scaled = float(mean_squared_error(y_test, y_pred))
    mae_scaled = float(mean_absolute_error(y_test, y_pred))
    r2 = float(r2_score(y_test, y_pred))
    rmse_scaled = float(np.sqrt(mse_scaled))

    y_test_usd = scaler.inverse_transform(y_test.reshape(-1, 1)).ravel()
    y_pred_usd = scaler.inverse_transform(np.array(y_pred).reshape(-1, 1)).ravel()
    mae_usd = float(mean_absolute_error(y_test_usd, y_pred_usd))
    rmse_usd = float(np.sqrt(mean_squared_error(y_test_usd, y_pred_usd)))

    return {
        "train_samples": int(len(x_train)),
        "test_samples": int(len(x_test)),
        "r2": r2,
        "mae_scaled": mae_scaled,
        "mse_scaled": mse_scaled,
        "rmse_scaled": rmse_scaled,
        "mae_usd": mae_usd,
        "rmse_usd": rmse_usd,
    }
