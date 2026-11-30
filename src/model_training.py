
# ============================================================
# UPI FRAUD AWARENESS & BEHAVIOURAL RISK ANALYTICS
# File: model_training.py
# Purpose: Machine Learning Model Training and Evaluation
# ============================================================

from pathlib import Path

import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

from sklearn.model_selection import StratifiedKFold, cross_validate

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = (
    PROJECT_ROOT / "data" / "processed" / "upi_model_features.xlsx"
)

OUTPUT_DIR = PROJECT_ROOT / "outputs"
MODEL_DIR = PROJECT_ROOT / "models"

CV_RESULTS_FILE = OUTPUT_DIR / "cross_validation_results.xlsx"

MODEL_RESULTS_FILE = (
    OUTPUT_DIR / "machine_learning_model_comparison.xlsx"
)

MODEL_FILE = MODEL_DIR / "logistic_regression_pipeline.joblib"


# ============================================================
# 2. LOAD FEATURE DATASET
# ============================================================

def load_features():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Feature dataset not found: {DATA_FILE}. "
            "Run feature_engineering.py first."
        )

    df = pd.read_excel(DATA_FILE)

    if "fraud_target" not in df.columns:
        raise ValueError("fraud_target column is missing.")

    X = df.drop(columns=["fraud_target"])
    y = df["fraud_target"].astype(int)

    if y.nunique() != 2:
        raise ValueError("Target must contain both classes: 0 and 1.")

    print("\nDATASET INFORMATION")
    print("------------------------------")
    print("Dataset shape:", df.shape)
    print("Predictor shape:", X.shape)

    print("\nTarget distribution:")
    print(y.value_counts().sort_index())

    return X, y


# ============================================================
# 3. BUILD PREPROCESSING PIPELINE
# ============================================================

def build_preprocessor(X):

    categorical_cols = X.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    numerical_cols = X.select_dtypes(
        include=["number"]
    ).columns.tolist()

    transformers = []

    # Categorical preprocessing
    if categorical_cols:

        categorical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ])

        transformers.append(
            ("categorical", categorical_pipeline, categorical_cols)
        )

    # Numerical preprocessing
    if numerical_cols:

        numerical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="median"))
        ])

        transformers.append(
            ("numerical", numerical_pipeline, numerical_cols)
        )

    return ColumnTransformer(transformers=transformers)


# ============================================================
# 4. DEFINE MACHINE LEARNING MODELS
# ============================================================

def build_models():

    models = {

        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        ),

        "Decision Tree": DecisionTreeClassifier(
            max_depth=3,
            min_samples_leaf=5,
            class_weight="balanced",
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            max_depth=3,
            min_samples_leaf=5,
            class_weight="balanced",
            random_state=42
        )
    }

    return models


# ============================================================
# 5. MODEL EVALUATION USING CROSS-VALIDATION
# ============================================================

def evaluate_models(X, y):

    preprocessor = build_preprocessor(X)
    models = build_models()

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    scoring_metrics = {
        "accuracy": "accuracy",
        "precision": "precision",
        "recall": "recall",
        "f1": "f1",
        "roc_auc": "roc_auc"
    }

    results = []

    print("\nMODEL EVALUATION")
    print("------------------------------")

    for model_name, model in models.items():

        pipeline = Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", model)
        ])

        scores = cross_validate(
            pipeline,
            X,
            y,
            cv=cv,
            scoring=scoring_metrics,
            n_jobs=-1
        )

        model_result = {
            "Model": model_name,
            "Accuracy": scores["test_accuracy"].mean(),
            "Precision": scores["test_precision"].mean(),
            "Recall": scores["test_recall"].mean(),
            "F1-Score": scores["test_f1"].mean(),
            "ROC-AUC": scores["test_roc_auc"].mean()
        }

        results.append(model_result)

        print(f"\n{model_name}")
        print("Accuracy :", round(model_result["Accuracy"], 3))
        print("Precision:", round(model_result["Precision"], 3))
        print("Recall   :", round(model_result["Recall"], 3))
        print("F1-Score :", round(model_result["F1-Score"], 3))
        print("ROC-AUC  :", round(model_result["ROC-AUC"], 3))

    results_df = pd.DataFrame(results)

    # Save evaluation results
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results_df.to_excel(
        CV_RESULTS_FILE,
        index=False
    )

    results_df.to_excel(
        MODEL_RESULTS_FILE,
        index=False
    )

    print("\nCROSS-VALIDATION RESULTS")
    print("------------------------------")
    print(results_df.round(3).to_string(index=False))

    print("\nResults saved successfully!")

    return results_df


# ============================================================
# 6. TRAIN AND SAVE FINAL MODEL
# ============================================================

def train_final_model(X, y):

    preprocessor = build_preprocessor(X)

    final_pipeline = Pipeline([
        ("preprocessor", preprocessor),

        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            )
        )
    ])

    # Train using all available modelling records
    final_pipeline.fit(X, y)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        final_pipeline,
        MODEL_FILE
    )

    print("\nFINAL MODEL TRAINED")
    print("------------------------------")
    print("Algorithm: Logistic Regression")
    print("Training records:", len(X))
    print("Model saved at:", MODEL_FILE)

    return final_pipeline


# ============================================================
# 7. MAIN EXECUTION FUNCTION
# ============================================================

def run_model_training():

    print("=" * 60)
    print("UPI FRAUD AWARENESS - MACHINE LEARNING")
    print("=" * 60)

    X, y = load_features()

    results = evaluate_models(X, y)

    final_model = train_final_model(X, y)

    print("\nMODEL TRAINING COMPLETED SUCCESSFULLY!")
    print("=" * 60)

    return results, final_model


# ============================================================
# 8. EXECUTE PROGRAM
# ============================================================

if __name__ == "__main__":

    run_model_training()
