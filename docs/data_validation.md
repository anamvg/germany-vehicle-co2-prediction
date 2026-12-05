# Data Validation

## 1. Objective

This stage checks whether the extracted dataset satisfies the
expected selection criteria and whether its identifiers and
target values pass basic structural validation.

Validation is performed before data cleaning, feature engineering
and model training.

## 2. Dataset Under Validation

**Input file:**

`data/processed/germany_2024_m1_final.csv`

**Validation script:**

`src/germany_vehicle_co2_prediction/data/validate_germany.py`

## 3. Selection Criteria

| Column | Expected value |
|---|---|
| Country | DE |
| Ct | M1 |
| Status | F |
| year | 2024 |

## 4. Validation Results

The validation script processed 2,706,719 records.

| Check | Result | Status |
|---|---:|---|
| Expected record count | 2,706,719 | Passed |
| Wrong country | 0 | Passed |
| Wrong vehicle category | 0 | Passed |
| Wrong dataset status | 0 | Passed |
| Wrong reporting year | 0 | Passed |
| Missing vehicle IDs | 0 | Passed |
| Duplicate vehicle IDs | 0 | Passed |
| Invalid target values | 0 | Passed |
| Negative target values | 0 | Passed |

All nine implemented validation checks passed.

## 5. Target Variable Analysis

The target variable is `Ewltp (g/km)`.

| Target category | Number of records |
|---|---:|
| Missing | 9,572 |
| Zero | 380,071 |
| Positive | 2,317,076 |
| Negative | 0 |
| **Total** | **2,706,719** |

## 6. Interpretation

### Missing target values

The 9,572 records without a target value cannot be used directly
as supervised training examples.

They remain in the extracted dataset for traceability. Their
exclusion from training and target-based evaluation will be
handled during modelling data preparation.

### Zero target values

Zero values are not automatically considered errors.

Initial exploratory analysis found zero values associated with
electric and hydrogen fuel categories in this dataset.

These observations are retained. Their interpretation will be
examined further during exploratory analysis.

### Positive target values

The remaining 2,317,076 records contain positive WLTP CO2 values.

No negative target values were detected.

## 7. Data Cleaning Decisions

No records have been removed or modified during validation.

In particular:

- Missing target values have not been deleted.
- Zero target values have not been removed or replaced.
- Missing feature values have not been imputed.
- No feature columns have been removed.

These decisions will be considered during exploratory analysis

## 8. Conclusion

The temporary extracted dataset passed all nine implemented
validation checks.

It contains 2,706,719 unique German passenger-car records
for reporting year 2024 with Final status.

These checks establish structural consistency with the
selection criteria. They do not prove that every source value
is semantically correct or that the temporary archive is
identical to the official EEA publication.
