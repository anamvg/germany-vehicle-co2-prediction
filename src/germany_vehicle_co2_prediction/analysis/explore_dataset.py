from pathlib import Path

import pandas as pd


# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "germany_2024_m1_final.csv"
)


def main():
    print("=" * 70)
    print("GERMANY VEHICLE CO2 EMISSIONS - DATASET OVERVIEW")
    print("=" * 70)

    # Read the column names without loading the complete dataset
    columns = pd.read_csv(DATA_FILE, nrows=0).columns.tolist()

    print(f"\nNumber of columns: {len(columns)}")
    print("\nColumn names:")
    for column in columns:
        print(f"- {column}")

    # Select variables relevant to our initial analysis
    selected_columns = [
        "Country",
        "Ct",
        "Status",
        "year",
        "Ewltp (g/km)",
        "Ft",
        "Fm",
        "m (kg)",
        "ec (cm3)",
        "ep (KW)",
        "z (Wh/km)",
        "Electric range (km)",
    ]

    df = pd.read_csv(
        DATA_FILE,
        usecols=selected_columns,
        low_memory=False,
    )

    print("\n" + "=" * 70)
    print("DATASET DIMENSIONS")
    print("=" * 70)

    print(f"Number of records: {len(df):,}")
    print(f"Number of selected variables: {len(df.columns)}")

    print("\nData types:")
    print(df.dtypes)

    print("\nFirst five records:")
    print(df.head().to_string(index=False))

    print("\n" + "=" * 70)
    print("DESCRIPTIVE STATISTICS")
    print("=" * 70)

    numeric_columns = [
        "Ewltp (g/km)",
        "m (kg)",
        "ec (cm3)",
        "ep (KW)",
        "z (Wh/km)",
        "Electric range (km)",
    ]

    print(df[numeric_columns].describe().round(2).to_string())

    print("\n" + "=" * 70)
    print("FUEL TYPE DISTRIBUTION")
    print("=" * 70)

    print(df["Ft"].value_counts(dropna=False).to_string())

    print("\n" + "=" * 70)
    print("MISSING VALUES")
    print("=" * 70)

    missing = df.isna().sum()
    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values in the selected variables.")
    else:
        print(missing.to_string())

    print("\nDataset exploration completed.")


if __name__ == "__main__":
    main()
