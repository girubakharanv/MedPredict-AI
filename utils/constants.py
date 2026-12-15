"""Shared constants and schema definitions for MedPredict AI."""

from __future__ import annotations

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = ROOT_DIR / "insurance.csv"
MODEL_PATH = ROOT_DIR / "best_regression_model.pkl"
SCALER_PATH = ROOT_DIR / "charges_scaler.pkl"
STYLES_PATH = ROOT_DIR / "assets" / "styles.css"

PROJECT_NAME = "MedPredict AI"
PROJECT_TITLE = "Medical Insurance Cost Prediction"
PROJECT_TAGLINE = "Intelligent Predictions. Smarter Healthcare Decisions."
PROJECT_DESCRIPTION = (
    "An AI-powered healthcare cost estimation platform that predicts medical insurance "
    "charges using Machine Learning based on demographic, lifestyle and health-related factors."
)

# Exact dataset categories and bounds verified from insurance.csv & app.py
SEX_OPTIONS = ["female", "male"]
SMOKER_OPTIONS = ["no", "yes"]
REGION_OPTIONS = ["southwest", "southeast", "northwest", "northeast"]

DEFAULT_CUSTOMER_INPUTS = {
    "age": 30,
    "children": 3,
    "sex": "female",
    "smoker": "no",
    "bmi": 28.50,
    "region": "southwest",
}

NUMERIC_BOUNDS = {
    "age": {"min": 18, "max": 64, "step": 1},
    "children": {"min": 0, "max": 5, "step": 1},
    "bmi": {"min": 15.0, "max": 55.0, "step": 0.1},
}

FEATURE_DESCRIPTIONS = [
    {
        "feature": "age",
        "type": "Integer (Numeric)",
        "range": "18 – 64 years",
        "description": "Age of the primary insurance beneficiary.",
    },
    {
        "feature": "sex",
        "type": "Categorical (Object)",
        "range": "female, male",
        "description": "Biological sex recorded on the insurance policy.",
    },
    {
        "feature": "bmi",
        "type": "Float (Numeric)",
        "range": "15.96 – 53.13 kg/m²",
        "description": "Body Mass Index providing an indicator of body weight relative to height.",
    },
    {
        "feature": "children",
        "type": "Integer (Numeric)",
        "range": "0 – 5 dependents",
        "description": "Number of dependents/children covered by the health insurance plan.",
    },
    {
        "feature": "smoker",
        "type": "Categorical (Object)",
        "range": "yes, no",
        "description": "Whether the beneficiary is an active tobacco smoker.",
    },
    {
        "feature": "region",
        "type": "Categorical (Object)",
        "range": "southwest, southeast, northwest, northeast",
        "description": "Residential US geographical region of the beneficiary.",
    },
    {
        "feature": "charges",
        "type": "Float (Target)",
        "range": "$1,121.87 – $63,770.43",
        "description": "Individual medical costs billed by health insurance (USD).",
    },
]

NAV_ITEMS = [
    {"key": "home", "label": "Home", "icon": "🏠", "page_path": "pages/home.py"},
    {"key": "predict", "label": "Predict", "icon": "🧮", "page_path": "pages/predict.py"},
    {"key": "about_model", "label": "About Model", "icon": "🧠", "page_path": "pages/about_model.py"},
    {"key": "dataset", "label": "Dataset", "icon": "🗄️", "page_path": "pages/dataset.py"},
    {"key": "contact", "label": "Contact", "icon": "✉️", "page_path": "pages/contact.py"},
]
