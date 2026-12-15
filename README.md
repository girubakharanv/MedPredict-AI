<<<<<<< HEAD
<div align="center">

<br/>

<h1>MedPredict <span style="color:#FFB323;">AI</span></h1>
<h3>Medical Insurance Cost Prediction</h3>

<p><strong>Intelligent Predictions. Smarter Healthcare Decisions.</strong></p>

<p>
  An end-to-end Machine Learning web application built with <strong>Python</strong>, <strong>Scikit-learn</strong>, and <strong>Streamlit</strong> that estimates annual medical insurance charges using a trained <strong>Gradient Boosting Regression</strong> pipeline.
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.12-FFB323?style=for-the-badge&logo=python&logoColor=111111&labelColor=0D1117" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Scikit--learn-1.6.1-FFB323?style=for-the-badge&logo=scikitlearn&logoColor=111111&labelColor=0D1117" alt="Scikit-learn 1.6.1" />
  <img src="https://img.shields.io/badge/Streamlit-1.68.0-FFB323?style=for-the-badge&logo=streamlit&logoColor=111111&labelColor=0D1117" alt="Streamlit 1.68.0" />
  <img src="https://img.shields.io/badge/Pandas-3.1.2-FFB323?style=for-the-badge&logo=pandas&logoColor=111111&labelColor=0D1117" alt="Pandas 3.1.2" />
  <img src="https://img.shields.io/badge/NumPy-2.5.5-FFB323?style=for-the-badge&logo=numpy&logoColor=111111&labelColor=0D1117" alt="NumPy 2.5.5" />
  <img src="https://img.shields.io/badge/Model-Gradient%20Boosting-FFB323?style=for-the-badge&labelColor=0D1117" alt="Gradient Boosting Regression" />
  <img src="https://img.shields.io/badge/License-Not%20Specified-8A8F98?style=for-the-badge&labelColor=0D1117" alt="License Not Specified" />
</p>

<p>
  <a href="#live-demo">Live Demo</a> &bull;
  <a href="#project-preview">Preview</a> &bull;
  <a href="#model-information">Model Metrics</a> &bull;
  <a href="#installation-and-setup">Installation</a> &bull;
  <a href="#deployment">Deployment</a>
</p>

</div>

---

## Live Demo

> **Deployment Status:** Pending deployment to Streamlit Community Cloud.

- **Web Application:** [Launch MedPredict AI](YOUR_STREAMLIT_APP_URL) *(replace `YOUR_STREAMLIT_APP_URL` after deploying)*

---

## Project Preview

MedPredict AI is organized as a multi-page Streamlit application with five navigation views:

| Page | File | Purpose |
|---|---|---|
| **Home** | `pages/home.py` | Landing overview with quick-start CTA and live model accuracy summary |
| **Predict** | `pages/predict.py` | Interactive customer input form, input validation, live USD cost prediction, and reset control |
| **About Model** | `pages/about_model.py` | Technical breakdown of regression, feature engineering, preprocessing pipeline, workflow, and test-set metrics |
| **Dataset** | `pages/dataset.py` | Live `insurance.csv` inspection: row/column audit, missing/duplicate check, schema, summary stats, preview, and CSV download |
| **Contact** | `pages/contact.py` | Project summary, technology stack badges, and developer contact links |

### Adding Screenshots

No static screenshot files are currently stored in the repository. To display live previews on GitHub, save screenshots of the running application under `assets/README/` using the structure below:

```text
assets/
└── README/
    ├── dashboard.png       # Home page
    ├── prediction.png      # Predict page with input form and result card
    ├── model-details.png   # About Model page with pipeline & evaluation metrics
    ├── dataset.png         # Dataset explorer page
    └── contact.png         # Contact & Credits page
```

Once the images are added, embed them in this section with relative paths:

```markdown
![MedPredict AI Dashboard](assets/README/dashboard.png)
![MedPredict AI Prediction](assets/README/prediction.png)
![MedPredict AI Model Details](assets/README/model-details.png)
![MedPredict AI Contact](assets/README/contact.png)
```

---

## About the Project

**MedPredict AI** is a Machine Learning-powered healthcare cost estimation platform that predicts annual individual medical insurance charges (`charges` in USD) from demographic, clinical, and lifestyle attributes.

### Problem Statement & Motivation

Medical insurance costs vary significantly based on factors such as age, Body Mass Index (BMI), tobacco use, dependents, and region. Manual estimation often misses non-linear interactions between risk factors (for example, how smoking status compounds with age and higher BMI). MedPredict AI addresses this by wrapping a trained Scikit-learn regression pipeline inside an accessible web interface so users can test scenarios and inspect both the underlying dataset and evaluation metrics.

### How Machine Learning Is Applied

1. **Preprocessing & Feature Engineering:** Raw inputs are validated against dataset bounds, enriched with domain-derived features (`is_obese` and `age_group`), imputed, scaled (`StandardScaler`), and one-hot encoded (`OneHotEncoder`) inside a `ColumnTransformer`.
2. **Ensemble Regression:** A trained `GradientBoostingRegressor` predicts standardized insurance charges.
3. **Inverse Scaling:** Predictions are converted back to US dollars using the preserved target scaler (`charges_scaler.pkl`).

### Target Users

- **Individuals & Policy Explorers** seeking an analytical estimate of how lifestyle and demographic attributes affect annual healthcare charges.
- **Students, Analysts & Recruiters** reviewing an end-to-end supervised regression workflow deployed with Streamlit.

> **Disclaimer:** Predictions generated by MedPredict AI are Machine Learning estimates for informational and analytical purposes only and do not represent official insurance quotations.

---

## Key Features

### Implemented Features

- **Real-Time Insurance Cost Estimation:** Validates user inputs (`age`, `sex`, `bmi`, `children`, `smoker`, `region`), executes `best_regression_model.pkl`, and inverse-transforms outputs via `charges_scaler.pkl` to USD.
- **Multi-Page Streamlit Navigation:** Custom sidebar navigation across **Home**, **Predict**, **About Model**, **Dataset**, and **Contact** (`app.py` and `components/layout.py`).
- **Interactive Input Form & Reset Control:** Numeric bounds and category enforcement (`utils/ml_pipeline.py`) with session-state persistence and one-click reset (`utils/data_loader.py`).
- **Training-Time Feature Parity:** Automatically reproduces `is_obese` and `age_group` during inference in the exact column order used during training.
- **Live Model Evaluation Page:** Computes and displays `R²`, `MAE`, `MSE`, and `RMSE` directly on the held-out 20% test split (`268` records) using the serialized artifacts.
- **Dataset Explorer & CSV Export:** Inspects `insurance.csv` (`1,338` rows, `7` columns), audits missing values (`0`) and duplicates (`1`), shows descriptive statistics, previews the first 20 rows, and provides CSV download.
- **Custom Styling & Vector Graphics:** Styled via `assets/styles.css` with custom SVG illustrations and icons in `assets/illustrations.py`.

*(See [Future Enhancements](#future-enhancements) for planned capabilities not yet implemented.)*

---

## Input Features

The model accepts **6 raw input features** matching the schema of `insurance.csv` and enforces valid ranges in `utils/constants.py` and `utils/ml_pipeline.py`:

| Feature | Type | Valid Range / Values | Description |
|---|---|---|---|
| `age` | Integer | `18 – 64` | Age of the primary insurance beneficiary (years) |
| `sex` | Categorical | `female`, `male` | Biological sex category recorded in the dataset |
| `bmi` | Float | `15.0 – 55.0` *(dataset: `15.96 – 53.13`)* | Body Mass Index (`kg/m²`) |
| `children` | Integer | `0 – 5` | Number of dependent children covered by the plan |
| `smoker` | Categorical | `no`, `yes` | Whether the beneficiary is an active smoker |
| `region` | Categorical | `southwest`, `southeast`, `northwest`, `northeast` | Residential US geographical region |

### Engineered Features

Created in both `project.ipynb` and `engineer_features()` in `utils/ml_pipeline.py`:

| Engineered Feature | Derivation | Purpose |
|---|---|---|
| `is_obese` | `int(bmi > 30)` (`0` or `1`) | Binary clinical obesity indicator capturing elevated health cost risk above the BMI > 30 threshold; included as a numeric feature in `ColumnTransformer` |
| `age_group` | `pd.cut(age, bins=[0, 18, 30, 50, 100], labels=["Teen", "Young_Adult", "Adult", "Senior"])` | Age-bracket categorization generated during feature engineering to preserve exact training-time DataFrame schema (`category` dtype) |

---

## Machine Learning Workflow

The diagram below reflects the exact training pipeline in `project.ipynb` and inference flow in `utils/ml_pipeline.py`:

```mermaid
flowchart TD
    A["insurance.csv (1,338 rows x 7 columns)"] --> B["Data Audit & Duplicate Removal (1,337 unique rows, 0 nulls)"]
    B --> C["Exploratory Data Analysis & Boxplot Inspection"]
    C --> D["Feature Engineering (is_obese, age_group)"]
    D --> E["Target Standardization: StandardScaler on charges (charges_scaler.pkl)"]
    E --> F["80/20 Train-Test Split (1,069 Train / 268 Test, random_state=42)"]
    F --> G["ColumnTransformer: Numeric (Median Imputer + StandardScaler) & Categorical (Mode Imputer + OneHotEncoder)"]
    G --> H["5-Fold Cross-Validation: Linear Regression vs Random Forest vs Gradient Boosting"]
    H --> I["Train Best Model: GradientBoostingRegressor (random_state=42)"]
    I --> J["Evaluate on Held-Out Test Split (R2 = 0.9001, MAE = $2,548.69 USD)"]
    I --> K["Serialize Pipeline (best_regression_model.pkl)"]
    K --> L["Streamlit App (app.py + utils/ml_pipeline.py)"]
    E --> L
    L --> M["Inverse-Transform Prediction to Annual USD Charges"]
```

---

## Model Information

### Problem Formulation & Algorithm Selection

Predicting annual medical insurance charges is a **supervised regression** problem with a continuous target (`charges`). In `project.ipynb`, three regression pipelines sharing the same `ColumnTransformer` preprocessor were benchmarked on the `1,069`-row training set using **5-fold cross-validation** (`scoring='neg_mean_squared_error'`):

| Model | Configuration | 5-Fold CV Score *(negated MSE)* |
|---|---|---|
| Linear Regression | `LinearRegression()` | `0.249` |
| Random Forest | `RandomForestRegressor(n_estimators=200, random_state=42)` | `0.165` |
| **Gradient Boosting** *(Selected)* | `GradientBoostingRegressor(random_state=42)` | **`0.157`** |

**Why Gradient Boosting Regression:** `GradientBoostingRegressor` builds decision trees sequentially, where each new tree fits the residual errors of the combined preceding trees. This captures non-linear interactions (such as smoking status combined with BMI and age) more accurately than linear regression and achieved the lowest cross-validated error among the tested candidates.

### Preprocessing & Inference Pipeline

- **Numeric Transformer** (`['age', 'bmi', 'children', 'is_obese']`): `SimpleImputer(strategy='median')` &rarr; `StandardScaler()`
- **Categorical Transformer** (`['sex', 'smoker', 'region']`): `SimpleImputer(strategy='most_frequent')` &rarr; `OneHotEncoder(handle_unknown='ignore')`
- **Target Scaling:** `charges` is standardized during training using `StandardScaler()` (`charges_scaler.pkl`). During inference in `predict_insurance_cost()`, the pipeline predicts the standardized value and `charges_scaler.inverse_transform()` restores the USD estimate.

### Held-Out Test Evaluation Metrics

Evaluated on the **268 held-out test records** (`20%` split, `random_state=42`), verified in both `project.ipynb` and `compute_model_evaluation_metrics()` in `utils/ml_pipeline.py`:

| Metric | Standardized Target Scale | USD Scale |
|---|---|---|
| **R² Score** | `0.9001` *(90.01% variance explained)* | `0.9001` |
| **Mean Absolute Error (MAE)** | `0.2105` | `$2,548.69` |
| **Mean Squared Error (MSE)** | `0.1252` | — |
| **Root Mean Squared Error (RMSE)** | `0.3538` | `$4,283.54` |

---

## Technology Stack

<p>
  <img src="https://img.shields.io/badge/Python-3.12-FFB323?style=flat-square&logo=python&logoColor=111111&labelColor=0D1117" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-1.68.0-FFB323?style=flat-square&logo=streamlit&logoColor=111111&labelColor=0D1117" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Scikit--learn-1.6.1-FFB323?style=flat-square&logo=scikitlearn&logoColor=111111&labelColor=0D1117" alt="Scikit-learn" />
  <img src="https://img.shields.io/badge/Pandas-3.1.2-FFB323?style=flat-square&logo=pandas&logoColor=111111&labelColor=0D1117" alt="Pandas" />
  <img src="https://img.shields.io/badge/NumPy-2.5.5-FFB323?style=flat-square&logo=numpy&logoColor=111111&labelColor=0D1117" alt="NumPy" />
  <img src="https://img.shields.io/badge/Joblib-1.6.0-FFB323?style=flat-square&labelColor=0D1117" alt="Joblib" />
  <img src="https://img.shields.io/badge/Plotly-7.2.0-FFB323?style=flat-square&logo=plotly&logoColor=111111&labelColor=0D1117" alt="Plotly" />
  <img src="https://img.shields.io/badge/Matplotlib%20%26%20Seaborn-Notebook%20EDA-FFB323?style=flat-square&labelColor=0D1117" alt="Matplotlib and Seaborn" />
  <img src="https://img.shields.io/badge/Git%20%26%20GitHub-Version%20Control-FFB323?style=flat-square&logo=github&logoColor=111111&labelColor=0D1117" alt="Git and GitHub" />
</p>

| Component | Role in Project |
|---|---|
| **Python (`3.12`)** | Core programming language for ML training and web app |
| **Streamlit (`1.68.0`)** | Multi-page web UI framework (`st.navigation`, `st.Page`, forms, caching) |
| **Scikit-learn (`1.6.1`)** | `Pipeline`, `ColumnTransformer`, `SimpleImputer`, `StandardScaler`, `OneHotEncoder`, `GradientBoostingRegressor`, and evaluation metrics |
| **Pandas (`3.1.2`) & NumPy (`2.5.5`)** | Data loading, deduplication, feature engineering (`pd.cut`), and numerical arrays |
| **Joblib (`1.6.0`)** | Loading `best_regression_model.pkl` and `charges_scaler.pkl` |
| **Plotly (`7.2.0`)** | Declared dependency in `requirements.txt` |
| **Matplotlib & Seaborn** | Exploratory data analysis and distribution/boxplot visualizations in `project.ipynb` |

---

## Project Structure

```text
MedPredict-AI/
├── .streamlit/
│   └── config.toml               # Streamlit dark theme, sidebar nav & telemetry settings
├── assets/
│   ├── illustrations.py          # Custom inline SVG brand logo, DNA helix, heart-pulse & UI icons
│   └── styles.css                # Custom glassmorphism & responsive layout stylesheet
├── components/
│   ├── __init__.py
│   └── layout.py                 # CSS injector, custom sidebar navigation & shared footer
├── pages/
│   ├── home.py                   # Landing page with CTA and live model accuracy card
│   ├── predict.py                # Customer details input form, validation, inference & reset
│   ├── about_model.py            # Regression explanation, feature engineering, workflow & metrics
│   ├── dataset.py                # Dataset profile, schema, summary stats, preview & CSV download
│   └── contact.py                # Project overview, tech stack & developer contact cards
├── utils/
│   ├── __init__.py
│   ├── constants.py              # Paths, valid bounds/categories, defaults & navigation items
│   ├── data_loader.py            # Cached CSV loader, dataset profiler & session-state helpers
│   └── ml_pipeline.py            # Cached model/scaler loaders, validation, feature engineering & metrics
├── .gitignore                    # Excludes virtual environments, caches, OS files & secrets
├── app.py                        # Main Streamlit entry point & page router
├── best_regression_model.pkl     # Serialized Scikit-learn Pipeline (~142.2 KB)
├── charges_scaler.pkl            # Serialized StandardScaler for target charges (~0.86 KB)
├── insurance.csv                 # Medical insurance dataset (1,338 rows × 7 columns, ~54.3 KB)
├── project.ipynb                 # Training, cross-validation comparison & evaluation notebook
├── README.md                     # Project documentation
└── requirements.txt              # Pinned Python package dependencies
```

---

## Installation and Setup

### Prerequisites

- **Python 3.12** (recommended to match `requirements.txt` and serialized Scikit-learn `1.6.1` artifacts)
- **Git**
- **VS Code** or any code editor

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd MedPredict-AI
```

*(If your local folder is named `Regression`, use `cd Regression`.)*

### Step 3: Create and Activate a Virtual Environment

**Windows (PowerShell / Command Prompt):**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

Once started, open the local URL printed in your terminal (typically `http://localhost:8501`) in your browser.

---

## Deployment

Follow these steps to deploy **MedPredict AI** on **Streamlit Community Cloud**:

1. **Push to GitHub:** Ensure `app.py`, `pages/`, `components/`, `utils/`, `assets/`, `.streamlit/config.toml`, `requirements.txt`, `best_regression_model.pkl`, `charges_scaler.pkl`, and `insurance.csv` are committed (virtual environments `.venv/` and `.venv312/` are excluded by `.gitignore`).
2. **Sign In:** Go to [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with your GitHub account.
3. **Create App:** Click **New app** and connect your GitHub repository.
4. **Configure Deployment:**
   - Select the target branch (e.g., `main`).
   - Set **Main file path** to `app.py`.
5. **Deploy:** Click **Deploy** and wait for dependencies in `requirements.txt` to install.
6. **Verify:** Test the **Predict**, **About Model**, **Dataset**, and **Contact** pages on the live URL and update the link in [Live Demo](#live-demo).

### Artifact & Compatibility Notes

- **Lightweight Artifacts:** `best_regression_model.pkl` (`145,565` bytes / ~142.2 KB), `charges_scaler.pkl` (`879` bytes / ~0.86 KB), and `insurance.csv` (`55,628` bytes / ~54.3 KB) fit well within GitHub's 100 MB limit and require no Git LFS.
- **Scikit-learn Version Pin:** Keep `scikit-learn==1.6.1` pinned in `requirements.txt` so `joblib.load("best_regression_model.pkl")` matches the exact version used during training in `project.ipynb`.

---

## Future Enhancements

The following improvements are **planned** and **not yet implemented**:

- **Additional Model Benchmarking in UI:** Expose interactive comparisons across Linear Regression, Random Forest, XGBoost, and tuned Gradient Boosting models directly in the web app.
- **Explainable AI (SHAP):** Add per-prediction SHAP waterfall/force explanations to show how each input (e.g., `smoker`, `bmi`, `age`) contributes to the predicted USD cost.
- **Prediction History & What-If Analysis:** Allow users to compare multiple saved scenarios side by side.
- **Model Monitoring & Drift Checks:** Track input distribution shifts against the training baseline.
- **Enhanced Accessibility & Export:** Add downloadable PDF/CSV estimate summaries for predicted cases.

---

## Author Information

- **Name:** Girubakharan V
- **Role:** B.Tech Artificial Intelligence and Data Science Student
- **College:** Saranathan College of Engineering
- **GitHub:** [https://github.com/girubakharanv](https://github.com/girubakharanv)
- **LinkedIn:** [https://www.linkedin.com/in/girubakharanv/](https://www.linkedin.com/in/girubakharanv/)
- **Email:** [girubakharanv@gmail.com](girubakharanv@gamil.com)

---

## Acknowledgements

Built with open-source libraries and tools from the Python data science ecosystem:

- [Python](https://www.python.org/)
- [Scikit-learn](https://scikit-learn.org/)
- [Streamlit](https://streamlit.io/)
- [Pandas](https://pandas.pydata.org/) & [NumPy](https://numpy.org/)
- [Joblib](https://joblib.readthedocs.io/)
- [Matplotlib](https://matplotlib.org/) & [Seaborn](https://seaborn.pydata.org/)

---

## License

A `LICENSE` file has not yet been added to this repository, and a software license has not been specified.
=======
# MedPredict-AI
>>>>>>> 3b748b9081d7d50abb32c9071a116c67fe6ea0ce
