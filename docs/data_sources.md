# Data Sources and Acquisition

## 1. Primary Data Source

**Provider:** European Environment Agency (EEA)

**Dataset:** CO₂ emissions from new passenger cars

**Official data portal:** https://co2cars.apps.eea.europa.eu/

The European Environment Agency publishes data on CO₂ emissions and related technical characteristics of new passenger cars registered in European countries.

This project will use the EEA dataset as its primary data source.

## 2. Initial Dataset Scope

The initial development will focus on:

| Parameter | Planned selection |
|---|---|
| Reporting year | 2024 |
| Country of registration | Germany (DE) |
| Vehicle category | Passenger cars (M1) |
| Dataset status | Final (F) |
| Prediction target | CO₂ emissions (g/km) |

These selection criteria are provisional until the official dataset schema and available filter values can be inspected.

## 3. Data Acquisition Status

**Status: Pending — EEA service disruption**

On 3 December 2026, the EEA website displayed an announcement about a temporary disruption affecting several online services.

The interactive CO₂ data viewer and the EEA catalogue API were also inaccessible during the initial attempts to retrieve the dataset.

The acquisition process is therefore pending restoration of the relevant services.

No substitute or unofficial dataset will be used without verification and documentation.

## 4. Planned Acquisition Process

Once the EEA services are available, the following steps will be performed:

1. Access the official EEA dataset.
2. Identify the correct reporting year and dataset version.
3. Inspect the available variables and data types.
4. Retrieve the relevant records.
5. Filter German passenger cars.
6. Verify the dataset status and selection criteria.
7. Save the original dataset in `data/raw/`.
8. Record the acquisition date and source information.

## 5. Data Storage

The project will distinguish between:

- `data/raw/`: Original downloaded data, preserved without modification.
- `data/processed/`: Cleaned and transformed data prepared for analysis and modelling.

Raw and processed datasets will not be committed to Git unless a specific small, redistributable sample is deliberately selected.

## 6. Future Dataset Updates

The acquisition workflow should be designed to support additional reporting years.

Potential future extensions include:

- 2025 Final dataset.
- 2026 Provisional dataset, when officially published.
- 2026 Final dataset, when available.

New reporting years will be evaluated separately before being incorporated into model development.

## 7. Data Provenance

The following information will be recorded for every acquired dataset:

- Data provider.
- Dataset title and version.
- Reporting year.
- Dataset status.
- Download date.
- Original source or download URL.
- Applied filters.
- Original filename.
- Relevant license and usage conditions.
