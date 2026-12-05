from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "germany_2024_m1_final.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "reports" / "tables"

# Variables whose missing values we want to investigate
ANALYSIS_COLUMNS = [
    "Ewltp (g/km)",
    "m (kg)",
    "Fm",
    "ec (cm3)",
    "ep (KW)",
    "z (Wh/km)",
    "Electric range (km)",
]


def main():
    print("=" * 75)
    print("MISSING VALUE ANALYSIS BY FUEL TYPE")
    print("=" * 75)

    # Load only the columns required for this analysis
    df = pd.read_csv(
        DATA_FILE,
        usecols=["Ft"] + ANALYSIS_COLUMNS,
        low_memory=False,
    )

    # Give records with missing fuel type an explicit group label.
    # This changes only the analysis copy, not the original dataset.
    df["Ft"] = df["Ft"].fillna("Missing fuel type")

    # Count the number of records in each fuel group
    group_sizes = df.groupby("Ft").size()

    # Create a True/False table indicating missing values
    missing_flags = df[ANALYSIS_COLUMNS].isna()
    missing_flags["Ft"] = df["Ft"]

    # Count missing values within each fuel group
    missing_counts = missing_flags.groupby("Ft")[ANALYSIS_COLUMNS].sum()

    # Calculate missing percentages within each fuel group
    missing_percentages = (
        missing_counts
        .div(group_sizes, axis=0)
        .mul(100)
    )

    print("\nRECORDS PER FUEL TYPE")
    print("-" * 75)
    print(group_sizes.to_string())

    print("\nMISSING VALUE COUNTS BY FUEL TYPE")
    print("-" * 75)
    print(missing_counts.to_string())

    print("\nMISSING VALUE PERCENTAGES BY FUEL TYPE (%)")
    print("-" * 75)
    print(missing_percentages.round(2).to_string())

    # Save the results in a structured CSV file
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = []

    for fuel_type in group_sizes.index:
        for column in ANALYSIS_COLUMNS:
            results.append({
                "fuel_type": fuel_type,
                "records": int(group_sizes.loc[fuel_type]),
                "variable": column,
                "missing_count": int(
                    missing_counts.loc[fuel_type, column]
                ),
                "missing_percentage": round(
                    missing_percentages.loc[fuel_type, column], 2
                ),
            })

    results_df = pd.DataFrame(results)

    output_file = OUTPUT_DIR / "missing_values_by_fuel_type.csv"
    results_df.to_csv(output_file, index=False)

    print("\nRESULT FILE")
    print("-" * 75)
    print(f"Saved to: {output_file}")

    print("\nMissing value analysis completed.")


if __name__ == "__main__":
    main()
