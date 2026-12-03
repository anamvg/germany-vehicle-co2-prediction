# Germany Vehicle CO₂ Emissions Prediction

## Project Overview

This project develops a machine learning model to predict the CO₂ emissions of passenger cars in Germany based on their technical and vehicle specifications.

The project uses openly available data published by the **European Environment Agency (EEA)** on CO₂ emissions from new passenger cars registered in Europe.

The goal is to demonstrate an end-to-end Data Science workflow, from data acquisition and exploratory analysis to model development, evaluation, and potential deployment.

## Project Objectives

- Explore and understand real-world vehicle emissions data.
- Identify the vehicle characteristics most strongly associated with CO₂ emissions.
- Develop and compare machine learning regression models.
- Evaluate model performance using appropriate regression metrics.
- Build a reproducible and well-documented machine learning pipeline.

## Data Source

**European Environment Agency (EEA)**

[CO₂ emissions from new passenger cars](https://co2cars.apps.eea.europa.eu/)

The dataset contains information about new passenger cars registered in Europe, including technical characteristics and reported CO₂ emissions.

The initial analysis will focus on vehicles registered in Germany. The precise dataset version, observation period, selection criteria, and preprocessing decisions will be documented during data acquisition.

## Machine Learning Problem

This is a **supervised regression problem**.

- **Target variable:** Vehicle CO₂ emissions (g CO₂/km).
- **Input features:** Vehicle specifications, such as fuel type, engine characteristics, mass, and other relevant technical attributes, depending on data availability.
- **Expected output:** Predicted CO₂ emissions in grams per kilometre.

## Technology Stack

- **Python 3.12**
- **pandas** — data manipulation and analysis
- **NumPy** — numerical computing
- **Matplotlib / Seaborn** — data visualization
- **Scikit-learn** — machine learning
- **Jupyter** — exploratory analysis and experimentation
- **uv** — Python environment and dependency management
- **Git / GitHub** — version control and project collaboration

## Project Structure

```text
germany-vehicle-co2-prediction/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
│   └── figures/
├── src/
│   └── germany_vehicle_co2_prediction/
│       ├── data/
│       ├── features/
│       ├── models/
│       └── visualization/
├── tests/
├── README.md
├── pyproject.toml
└── uv.lock
```

## Reproducibility

Clone the repository:

```bash
git clone https://github.com/anamvg/germany-vehicle-co2-prediction.git
cd germany-vehicle-co2-prediction
```

Install the project dependencies:

```bash
uv sync --all-groups
```

## Project Status

<ins>Phase 1 — Project setup</ins>

- [x] Initial repository structure
- [x] Python environment and dependency management
- [x] Git and GitHub setup
- [ ] Data acquisition
- [ ] Data quality assessment and exploratory data analysis
- [ ] Data preprocessing and feature engineering
- [ ] Model development and comparison
- [ ] Model evaluation
- [ ] Final documentation

## License

A license will be selected before the project is published as a reusable open-source contribution.
