
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "upi_survey_cleaned.xlsx"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "upi_model_features.xlsx"

TARGET_COL = (
    "Q8. In the past 12 months, have you experienced confirmed UPI-related fraud?"
)

YES_LABEL = "Yes, I experienced confirmed UPI-related fraud."
NO_LABEL = "No, I have not experienced confirmed UPI-related fraud."

FEATURE_COLS = [
    "Q1. What is your age group?",
    "Q2. What is your occupation?",
    "Q3. How long have you been using UPI?",
    "Q4. Which UPI applications do you use?",
    "Q5. How frequently do you use UPI?",
    "Q6. What is your usual UPI transaction amount?",
    "Q12. Have you received suspicious UPI payment requests, messages, calls, or links?",
    "Q13. Do you know that you should never share your UPI PIN or OTP with anyone?",
    "Q14. Have you ever clicked a suspicious payment link or opened a suspicious payment request?",
    "Q15. Have you ever shared confidential payment credentials with someone who contacted you unexpectedly?",
    "Q16. How often do you verify the recipient's name and payment amount before authorizing a UPI payment?",
    "Q17. How often do you check your transaction notifications or bank statements for unfamiliar transactions?",
    "Q18. How confident are you in identifying a fake UPI payment request or scam message?"
]


def load_cleaned_data():
    """Load the cleaned survey dataset."""
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "Cleaned dataset not found. Run preprocessing.py first."
        )

    return pd.read_excel(INPUT_FILE)


def create_model_dataset(df):
    """Create a binary classification dataset from confirmed responses."""

    required_columns = [TARGET_COL] + FEATURE_COLS
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Keep only confirmed fraud and no-confirmed-fraud responses.
    model_df = df[df[TARGET_COL].isin([YES_LABEL, NO_LABEL])].copy()

    # Target: 1 = confirmed fraud, 0 = no confirmed fraud.
    model_df["fraud_target"] = (
        model_df[TARGET_COL] == YES_LABEL
    ).astype(int)

    X = model_df[FEATURE_COLS].copy()
    y = model_df["fraud_target"].copy()

    return X, y


def save_features(X, y):
    """Export predictors and target to Excel."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    feature_export = X.copy()
    feature_export["fraud_target"] = y

    feature_export.to_excel(OUTPUT_FILE, index=False)

    print("Feature engineering completed!")
    print("Feature dataset shape:", feature_export.shape)
    print("\nTarget distribution:")
    print(y.value_counts().sort_index())
    print("\nSaved at:", OUTPUT_FILE)

    return feature_export


def run_feature_engineering():
    df = load_cleaned_data()
    X, y = create_model_dataset(df)
    return save_features(X, y)


if __name__ == "__main__":
    run_feature_engineering()
