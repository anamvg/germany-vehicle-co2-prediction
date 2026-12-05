from pathlib import Path

import pandas as pd


# Locate the project root independently of the current terminal directory.
PROJECT_ROOT = Path(__file__).resolve().parents[3]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "archive_extract"
    / "eu_2024.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "germany_2024_m1_final.csv"
)

CHUNK_SIZE = 200_000

# Selection criteria
COUNTRY = "DE"
VEHICLE_CATEGORY = "M1"
DATASET_STATUS = "F"
REPORTING_YEAR = 2024

TARGET_COLUMN = "Ewltp (g/km)"


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Remove an older generated output so that repeated runs
    # do not accidentally append duplicate records.
    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()

    total_rows = 0
    selected_rows = 0
    missing_target = 0
    first_chunk = True

    print("Starting German vehicle data extraction...")
    print(f"Input:  {INPUT_FILE}")
    print(f"Output: {OUTPUT_FILE}")

    for chunk_number, chunk in enumerate(
        pd.read_csv(
            INPUT_FILE,
            encoding="utf-8-sig",
            chunksize=CHUNK_SIZE,
        ),
        start=1,
    ):
        total_rows += len(chunk)

        mask = (
            chunk["Country"].eq(COUNTRY)
            & chunk["Ct"].eq(VEHICLE_CATEGORY)
            & chunk["Status"].eq(DATASET_STATUS)
            & pd.to_numeric(chunk["year"], errors="coerce").eq(REPORTING_YEAR)
        )

        germany = chunk.loc[mask].copy()

        if not germany.empty:
            missing_target += germany[TARGET_COLUMN].isna().sum()
            selected_rows += len(germany)

            germany.to_csv(
                OUTPUT_FILE,
                mode="w" if first_chunk else "a",
                header=first_chunk,
                index=False,
            )

            first_chunk = False

        print(
            f"Chunk {chunk_number}: "
            f"{total_rows:,} source rows processed; "
            f"{selected_rows:,} German records selected."
        )

    if selected_rows == 0:
        raise ValueError("No records matched the selection criteria.")

    print("\nEXTRACTION SUMMARY")
    print("------------------")
    print(f"Source records processed: {total_rows:,}")
    print(f"German M1 Final records:  {selected_rows:,}")
    print(f"Missing target values:   {missing_target:,}")
    print(f"Output file:              {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
