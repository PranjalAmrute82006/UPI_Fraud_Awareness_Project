
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT / "data" / "processed" / "upi_survey_cleaned.xlsx"
)

OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_FILE = OUTPUT_DIR / "statistical_analysis.xlsx"

FRAUD_COL = (
    "Q8. In the past 12 months, have you experienced confirmed UPI-related fraud?"
)

AGE_COL = "Q1. What is your age group?"
OCCUPATION_COL = "Q2. What is your occupation?"
FREQUENCY_COL = "Q5. How frequently do you use UPI?"
AWARENESS_COL = (
    "Q13. Do you know that you should never share your UPI PIN or OTP with anyone?"
)
SUSPICIOUS_COL = (
    "Q12. Have you received suspicious UPI payment requests, messages, calls, or links?"
)


def load_cleaned_data():
    """Load the cleaned survey dataset."""
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {INPUT_FILE}. "
            "Run preprocessing.py first."
        )

    return pd.read_excel(INPUT_FILE)


def get_response_distribution(df, column):
    """Return response counts and percentages."""
    counts = df[column].value_counts(dropna=False)

    result = pd.DataFrame({
        "Response": counts.index.astype(str),
        "Count": counts.values,
        "Percentage": (counts.values / len(df) * 100).round(2)
    })

    return result


def get_fraud_by_occupation(df):
    """Compare reported fraud responses across occupations."""
    return pd.crosstab(
        df[OCCUPATION_COL],
        df[FRAUD_COL],
        margins=True
    )


def generate_analysis(df):
    """Generate key survey analysis tables."""
    summary = pd.DataFrame({
        "Metric": [
            "Total survey responses",
            "Total columns",
            "Duplicate records",
            "Missing cells"
        ],
        "Value": [
            len(df),
            len(df.columns),
            int(df.duplicated().sum()),
            int(df.isna().sum().sum())
        ]
    })

    fraud_distribution = get_response_distribution(df, FRAUD_COL)
    age_distribution = get_response_distribution(df, AGE_COL)
    occupation_distribution = get_response_distribution(df, OCCUPATION_COL)
    frequency_distribution = get_response_distribution(df, FREQUENCY_COL)
    awareness_distribution = get_response_distribution(df, AWARENESS_COL)
    suspicious_distribution = get_response_distribution(df, SUSPICIOUS_COL)

    occupation_fraud = get_fraud_by_occupation(df)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Dataset Summary", index=False)
        fraud_distribution.to_excel(writer, sheet_name="Fraud Distribution", index=False)
        age_distribution.to_excel(writer, sheet_name="Age Analysis", index=False)
        occupation_distribution.to_excel(writer, sheet_name="Occupation", index=False)
        frequency_distribution.to_excel(writer, sheet_name="UPI Frequency", index=False)
        awareness_distribution.to_excel(writer, sheet_name="PIN OTP Awareness", index=False)
        suspicious_distribution.to_excel(writer, sheet_name="Suspicious Messages", index=False)
        occupation_fraud.to_excel(writer, sheet_name="Occupation vs Fraud")

    print("Statistical analysis completed!")
    print("Analysis report:", OUTPUT_FILE)

    return fraud_distribution


def run_analysis():
    df = load_cleaned_data()
    fraud_results = generate_analysis(df)

    print("\nFraud experience distribution:")
    print(fraud_results)

    return fraud_results


if __name__ == "__main__":
    run_analysis()
