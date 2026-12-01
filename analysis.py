"""
Exploratory Data Analysis (EDA) on the Titanic Dataset
"""

import pandas as pd
import seaborn as sns


def run_eda():
    # 1. Load dataset
    df = sns.load_dataset("titanic")
    print("Dataset Shape:", df.shape)
    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nDataset Info:")
    df.info()

    print("\nStatistical Summary:")
    print(df.describe())

    # 2. Check missing values
    print("\nMissing Values Before Cleaning:")
    print(df.isna().sum())

    # 3. Clean missing values
    # Fill missing age using median grouped by pclass and sex
    df["age"] = df["age"].fillna(df.groupby(["pclass", "sex"])["age"].transform("median"))

    # Fill missing embarked and embark_town with mode
    df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
    df["embark_town"] = df["embark_town"].fillna(df["embark_town"].mode()[0])

    # Drop deck column due to >77% missing values
    df = df.drop(columns=["deck"])

    print("\nMissing Values After Cleaning:")
    print(df.isna().sum())

    # 4. Check duplicates and enforce categorical types
    print("\nDuplicate Rows Count:", df.duplicated().sum())
    categorical_cols = ["sex", "embarked", "class", "who", "embark_town", "alive"]
    for col in categorical_cols:
        df[col] = df[col].astype("category")

    # 5. Group and compare survival rates
    print("\n--- Survival Rate by Sex ---")
    sex_survival = (
        df.groupby("sex", observed=True)["survived"]
        .agg(["mean", "count"])
        .sort_values(by="mean", ascending=False)
    )
    sex_survival["survival_%"] = (sex_survival["mean"] * 100).round(2)
    print(sex_survival)

    print("\n--- Survival Rate by Ticket Class ---")
    class_survival = (
        df.groupby("pclass")["survived"]
        .agg(["mean", "count"])
        .sort_values(by="mean", ascending=False)
    )
    class_survival["survival_%"] = (class_survival["mean"] * 100).round(2)
    print(class_survival)

    df["age_band"] = pd.cut(
        df["age"],
        bins=[0, 12, 18, 40, 60, 100],
        labels=["Child (0-12)", "Teen (13-18)", "Adult (19-40)", "Middle-aged (41-60)", "Senior (60+)"],
    )
    print("\n--- Survival Rate by Age Band ---")
    age_survival = (
        df.groupby("age_band", observed=True)["survived"]
        .agg(["mean", "count"])
        .sort_values(by="mean", ascending=False)
    )
    age_survival["survival_%"] = (age_survival["mean"] * 100).round(2)
    print(age_survival)


if __name__ == "__main__":
    run_eda()
