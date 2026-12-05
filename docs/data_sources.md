# Data Sources and Acquisition

## 1. Intended Primary Data Source

**Provider:** European Environment Agency (EEA)

**Dataset:** CO2 emissions from new passenger cars

**Official data portal:** https://co2cars.apps.eea.europa.eu/

The European Environment Agency publishes data on CO2 emissions and technical characteristics of new passenger cars registered in European countries.

The EEA is the intended authoritative source for this project. The final dataset used for model development should be obtained from, or verified against, the corresponding official EEA publication.

## 2. Initial Dataset Scope

The initial project scope is:

| Parameter | Selection |
|---|---|
| Reporting year | 2024 |
| Country of registration | Germany (DE) |
| Vehicle category | Passenger cars (M1) |
| Dataset status | Final (F) |
| Prediction target | WLTP CO2 emissions (`Ewltp (g/km)`) |

The extracted records were filtered using these criteria.

## 3. EEA Service Availability

During the initial data acquisition attempts in December 2026, the EEA CO2 data portal and its associated data services were unavailable.

On 5 December 2026, an attempted request to the EEA SQL endpoint returned HTTP 503 (Service Unavailable).

Consequently, direct acquisition and independent verification against the official EEA dataset could not be completed at that time.

The EEA remains the intended primary source. The temporary archive described below was used only to continue development and exploratory data analysis.

## 4. Temporary Development Dataset

To avoid blocking project development, a temporary archive was obtained through a DataScientest project repository:

**Repository:** https://github.com/DataScientest-Studio/jul26_bds_int_co2

**Archive distribution link:** https://drive.google.com/file/d/1XJg47GvBsXUMxc4bFmNEzE2JYm6rfXK3/view?usp=sharing

The repository README describes the upstream data as originating from the EEA. However, the archive does not contain sufficient source documentation or metadata to independently establish the complete acquisition history, exact equivalence to the official EEA publication, or redistribution licence.

Therefore, the archive is treated as a temporary development source, not as an independently verified official EEA download.

### Archive integrity

The downloaded ZIP archive passed its integrity test.

**SHA-256:**

`d639feeb4c96aa19c3236cd71f7cce40aa73e4792b8197cae33048378e503858`

The extracted CSV file also passed the ZIP CRC32 integrity comparison.

### Extracted source file

The following archive member was extracted:

`data/raw/eu/2024.csv`

Local extraction path:

`data/raw/archive_extract/eu_2024.csv`

The extracted CSV contains 37 columns and records from multiple European countries.

## 5. Filtering and Processing

The temporary source file was processed to select records matching:

- Country: Germany (`DE`)
- Vehicle category: passenger cars (`M1`)
- Dataset status: Final (`F`)
- Reporting year: 2024

The resulting dataset contains **2,706,719 records**.

Of these records:

- 2,697,147 have a non-missing WLTP CO2 target.
- 9,572 have a missing WLTP CO2 target.

The extraction script is:

`src/germany_vehicle_co2_prediction/data/extract_germany.py`

The validation script is:

`src/germany_vehicle_co2_prediction/data/validate_germany.py`

The processed output is:

`data/processed/germany_2024_m1_final.csv`

The original extracted source and processed data are kept outside Git.

## 6. Data Storage

The project distinguishes between:

- `data/raw/`: Original source files and extracted source data, preserved without modification.
- `data/processed/`: Filtered and transformed data prepared for analysis and modelling.

Large raw and processed datasets are excluded from Git.

## 7. Remaining Verification Tasks

Before treating the dataset as the final project source, the following tasks remain:

1. Restore access to the official EEA data services.
2. Obtain the corresponding official 2024 Final dataset.
3. Verify the source version and variable definitions.
4. Compare the official data with the temporary development dataset.
5. Confirm the applicable licence and redistribution conditions.
6. Record the official acquisition date and source details.

Until these tasks are completed, results based on the temporary archive must be understood as development results whose equivalence to the official EEA publication has not been independently established.

## 8. Future Dataset Updates

The acquisition workflow should support additional reporting years.

Potential future extensions include:

- 2025 Final dataset.
- 2026 Provisional dataset, when officially published.
- 2026 Final dataset, when available.

New reporting years will be evaluated separately before incorporation into model development.
