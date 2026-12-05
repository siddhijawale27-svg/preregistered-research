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

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/preregistered-research.git
cd preregistered-research
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Synthetic Pipeline Validation

The pipeline is initially validated using synthetic data rather than actual research outcomes.

Run automated tests:

```bash
pytest -q
```

The tests validate:

1. Required input columns.
2. Handling of missing outcome values.
3. Duplicate participant removal.
4. Expected output columns.
5. Correctness of the centered outcome variable.

Run the pipeline manually:

```bash
python src/pipeline.py --input data/synthetic/fixture.csv --output data/processed/synthetic_output.csv
```

The Jupyter notebook `notebooks/synthetic_pipeline_check.ipynb` provides an interactive demonstration of this validation process.

## Reproducibility and Data Management

The project follows these principles:

- Preserve original raw data without modifying it.
- Keep intermediate and processed datasets separate.
- Use synthetic fixtures for data-blind pipeline validation.
- Record Python and package versions.
- Use fixed random seeds where applicable.
- Maintain documented research decisions.
- Record deviations from the preregistered analysis plan.
- Avoid committing confidential, identifiable, or restricted datasets.

The `requirements-lock.txt` file records pinned package versions for environment reproducibility.

## Expected Deliverables

| Deliverable | Location |
|---|---|
| Preregistration protocol | `docs/preregistration.md` |
| Reproducible repository | GitHub |
| Dependency lockfile | `requirements-lock.txt` |
| Pipeline implementation | `src/pipeline.py` |
| Synthetic pipeline tests | `tests/test_pipeline.py` |
| Notebook demonstration | `notebooks/synthetic_pipeline_check.ipynb` |

## Current Project Status

- [x] Repository structure established
- [x] Synthetic dataset created
- [x] Initial data pipeline implemented
- [x] Automated pipeline tests implemented
- [x] Jupyter notebook demonstration included
- [x] Dependency versions pinned
- [ ] Research question and study design finalized
- [ ] Preregistration completed and frozen
- [ ] Study-specific analysis implemented
- [ ] Real-data analysis and final reporting

## License

To be determined based on the project's intended distribution and data licensing requirements.

---

**Note:** This repository currently provides a reproducible research scaffold and synthetic pipeline validation. It does not claim that a study has been preregistered or that actual research findings have been produced.
