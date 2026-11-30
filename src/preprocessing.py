
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "upi_survey_responses.xlsx"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "upi_survey_cleaned.xlsx"


def load_raw_data():
    """Load the original UPI survey dataset."""
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Raw dataset not found: {RAW_FILE}")

    return pd.read_excel(RAW_FILE)


def clean_data(df):
    """Clean survey data without replacing unanswered responses."""
    cleaned_df = df.copy()

    occupation_col = "Q2. What is your occupation?"

    if occupation_col in cleaned_df.columns:
        cleaned_df[occupation_col] = (
            cleaned_df[occupation_col]
            .replace({
                "student": "Student",
                "Student ": "Student"
            })
        )

    cleaned_df = cleaned_df.drop_duplicates()

    return cleaned_df


def save_cleaned_data(df):
    """Save cleaned survey data to the processed folder."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_excel(OUTPUT_FILE, index=False)

    print("Cleaned dataset saved successfully!")
    print("Dataset shape:", df.shape)
    print("Output:", OUTPUT_FILE)


def run_preprocessing():
    df = load_raw_data()
    cleaned_df = clean_data(df)
    save_cleaned_data(cleaned_df)

    print("\nMissing cells:", cleaned_df.isna().sum().sum())
    print("Duplicate rows:", cleaned_df.duplicated().sum())

    return cleaned_df


if __name__ == "__main__":
    run_preprocessing()
