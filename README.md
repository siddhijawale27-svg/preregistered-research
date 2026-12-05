# Preregistered Research Project

A reproducible research framework for conducting preregistered empirical analysis with a transparent and testable data-processing pipeline.

The project establishes a structured research workflow in which hypotheses, eligibility criteria, data transformations, statistical methods, effect sizes, and robustness checks are documented before analysing actual outcome data.

## Project Objectives

- Define a clear research question and preregister the study design.
- Establish reproducible data-processing procedures.
- Maintain separate raw, interim, processed, and synthetic datasets.
- Validate the pipeline using synthetic test fixtures.
- Maintain a consistent Python environment through dependency lockfiles.
- Document research decisions and analysis deviations.

## Repository Structure

```text
preregistered-research/
│
├── data/
│   ├── raw/                 # Original research data
│   ├── interim/             # Intermediate datasets
│   ├── processed/           # Cleaned datasets
│   └── synthetic/           # Synthetic test fixtures
│
├── docs/
│   └── preregistration.md   # Research protocol and analysis plan
│
├── notebooks/
│   └── synthetic_pipeline_check.ipynb
│
├── reports/
│   ├── figures/             # Generated visualizations
│   └── tables/              # Analysis tables
│
├── src/
│   └── pipeline.py          # Data-processing implementation
│
├── tests/
│   └── test_pipeline.py     # Automated pipeline tests
│
├── requirements.txt
├── requirements-lock.txt
├── .gitignore
└── README.md
```

## Research Preregistration

The research protocol is maintained in `docs/preregistration.md`.

It documents:

- Target population
- Exposure or intervention
- Comparator
- Primary and secondary outcomes
- Observation window
- Null and alternative hypotheses
- Inclusion and exclusion criteria
- Data transformations
- Statistical tests and models
- Effect sizes and confidence intervals
- Robustness and sensitivity checks

The protocol should be completed and frozen before accessing or analysing actual outcome data.

## Technology Stack

- **Programming Language:** Python
- **Data Processing:** Pandas
- **Testing Framework:** Pytest
- **Research Environment:** Jupyter Notebook
- **Version Control:** Git and GitHub

## Environment Setup

### 1. Clone
