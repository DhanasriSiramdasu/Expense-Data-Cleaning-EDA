
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# -------------------------------------------------
# 1. Define file paths
# -------------------------------------------------

DATA_PATH = "data/expenses.csv"
CLEAN_PATH = "data/clean.csv"
OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


# -------------------------------------------------
# 2. Load original dataset
# -------------------------------------------------

def load_data():

    df = pd.read_csv(DATA_PATH)

    print("\nORIGINAL DATASET")
    print(df.head())

    print("\nDataset Shape:", df.shape)

    return df


# -------------------------------------------------
# 3. Explore the original dataset
# -------------------------------------------------

def explore_data(df):

    print("\nDATASET INFORMATION")
    print(df.info())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Transaction IDs:")
    print(df[df.duplicated(
        subset=["Transaction_ID"], keep=False
    )])


# -------------------------------------------------
# 4. Clean the dataset
# -------------------------------------------------

def clean_data(df):

    df = df.copy()

    # Remove rows with missing transaction IDs
    df = df.dropna(subset=["Transaction_ID"])

    # Convert Amount into numeric format
    df["Amount"] = pd.to_numeric(
        df["Amount"], errors="coerce"
    )

    # Identify invalid negative expenses
    df.loc[df["Amount"] < 0, "Amount"] = np.nan

    # Fill missing amounts using median
    median_amount = df["Amount"].median()

    df["Amount"] = df["Amount"].fillna(median_amount)

    # Remove confirmed duplicate transactions
    df = df.drop_duplicates(
        subset=["Transaction_ID"],
        keep="first"
    )

    # Remove leading/trailing spaces from text columns
    text_columns = [
        "Category", "Description", "Payment_Mode"
    ]

    for column in text_columns:
        df[column] = df[column].astype(str).str.strip()

    # Convert date column
    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
    )

    # Remove rows with invalid dates
    df = df.dropna(subset=["Date"])

    # Reset index
    df = df.reset_index(drop=True)

    return df


# -------------------------------------------------
# 5. Perform exploratory data analysis
# -------------------------------------------------

def analyze_data(df):

    print("\nCLEANED DATASET")
    print(df.head())

    print("\nTotal Expenses:",
          round(df["Amount"].sum(), 2))

    print("Average Expense:",
          round(df["Amount"].mean(), 2))

    print("Maximum Expense:",
          df["Amount"].max())

    print("Minimum Expense:",
          df["Amount"].min())

    print("\nCategory-wise Expense Totals:")

    category_totals = df.groupby(
        "Category"
    )["Amount"].sum().sort_values(
        ascending=False
    )

    print(category_totals)

    print("\nTransaction Count by Category:")

    print(df["Category"].value_counts())

    return category_totals


# -------------------------------------------------
# 6. Generate bar chart
# -------------------------------------------------

def create_visualization(category_totals):

    plt.figure(figsize=(9, 5))

    category_totals.plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title("Category-wise Expense Analysis")

    plt.xlabel("Expense Category")

    plt.ylabel("Total Expense")

    plt.xticks(rotation=30)

    plt.tight_layout()

    chart_path = os.path.join(
        OUTPUT_DIR,
        "category_expenses.png"
    )

    plt.savefig(chart_path)

    plt.show()

    print("\nChart saved at:", chart_path)


# -------------------------------------------------
# 7. Save cleaned dataset
# -------------------------------------------------

def save_cleaned_data(df):

    df.to_csv(CLEAN_PATH, index=False)

    print("\nCleaned dataset saved at:", CLEAN_PATH)


# -------------------------------------------------
# 8. Main execution
# -------------------------------------------------

def main():

    df = load_data()

    explore_data(df)

    cleaned_df = clean_data(df)

    print("\nOriginal Records:", len(df))
    print("Cleaned Records:", len(cleaned_df))

    save_cleaned_data(cleaned_df)

    category_totals = analyze_data(cleaned_df)

    create_visualization(category_totals)

    print("\nPROJECT EXECUTED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
