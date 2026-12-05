
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "germany_2024_m1_final.csv"
)

CHUNK_SIZE = 200_000

EXPECTED_COLUMNS = {
    "ID",
    "Country",
    "Ct",
    "Status",
    "year",
    "Ewltp (g/km)",
}


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    total_rows = 0
    invalid_country = 0
    invalid_category = 0
    invalid_status = 0
    invalid_year = 0

    missing_ids = 0
    duplicate_ids = 0
    seen_ids = set()

    missing_target = 0
    zero_target = 0
    positive_target = 0
    negative_target = 0
    invalid_target = 0

    columns = list(EXPECTED_COLUMNS)

    for chunk in pd.read_csv(
        INPUT_FILE,
        encoding="utf-8-sig",
        usecols=columns,
        chunksize=CHUNK_SIZE,
    ):
        total_rows += len(chunk)

        invalid_country += (~chunk["Country"].eq("DE")).sum()
        invalid_category += (~chunk["Ct"].eq("M1")).sum()
        invalid_status += (~chunk["Status"].eq("F")).sum()

        year = pd.to_numeric(chunk["year"], errors="coerce")
        invalid_year += (~year.eq(2024)).sum()

        # Check missing and duplicate identifiers.
        missing_ids += chunk["ID"].isna().sum()

        ids = chunk["ID"].dropna().astype(str)

        duplicate_ids += ids.duplicated().sum()

        new_ids = set(ids) - seen_ids
        duplicate_ids += len(ids) - len(set(ids)) - 0
        duplicate_ids += len(set(ids) - new_ids)
        seen_ids.update(new_ids)

        # Check the target column.
        target = pd.to_numeric(
            chunk["Ewltp (g/km)"],
            errors="coerce",
        )

        missing_target += chunk["Ewltp (g/km)"].isna().sum()
        invalid_target += (
            chunk["Ewltp (g/km)"].notna() & target.isna()
        ).sum()

        zero_target += target.eq(0).sum()
        positive_target += target.gt(0).sum()
        negative_target += target.lt(0).sum()

    print("\nDATA VALIDATION REPORT")
    print("======================")
    print(f"Total records:              {total_rows:,}")
    print(f"Invalid country:             {invalid_country:,}")
    print(f"Invalid vehicle category:    {invalid_category:,}")
    print(f"Invalid dataset status:      {invalid_status:,}")
    print(f"Invalid reporting year:      {invalid_year:,}")
    print(f"Missing IDs:                 {missing_ids:,}")
    print(f"Duplicate IDs:               {duplicate_ids:,}")
    print(f"Missing CO2 target:          {missing_target:,}")
    print(f"Invalid CO2 target:          {invalid_target:,}")
    print(f"Zero CO2 values:             {zero_target:,}")
    print(f"Positive CO2 values:         {positive_target:,}")
    print(f"Negative CO2 values:         {negative_target:,}")

    print("\nVALIDATION CHECKS")
    print("=================")

    checks = {
        "Expected record count": total_rows == 2_706_719,
        "All records from Germany": invalid_country == 0,
        "All records are passenger cars": invalid_category == 0,
        "All records have Final status": invalid_status == 0,
        "All records are from 2024": invalid_year == 0,
        "No missing IDs": missing_ids == 0,
        "No duplicate IDs": duplicate_ids == 0,
        "No invalid target values": invalid_target == 0,
        "No negative target values": negative_target == 0,
    }

    for name, passed in checks.items():
        print(f"{'PASSED' if passed else 'FAILED'}: {name}")

    if not all(checks.values()):
        raise ValueError("One or more validation checks failed.")

    print("\nAll validation checks passed.")


if __name__ == "__main__":
    main()
