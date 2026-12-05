# Preregistered Research Project

A reproducible starter repository for a preregistered empirical analysis. The project is deliberately data-blind at setup: the pipeline is first checked using synthetic fixtures, before real outcome data are inspected.

## Status
- [ ] Complete `docs/preregistration.md` before accessing/analysing outcome data.
- [ ] Freeze inclusion/exclusion rules, transformations, tests, effect sizes and robustness checks.
- [x] Synthetic pipeline contract test included.
- [x] Raw/interim/processed/notebook/report structure included.
- [ ] Replace the example pipeline with the study-specific analysis only after preregistration.

## Quick start (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -q
python src/pipeline.py --input data/synthetic/fixture.csv --output data/processed/synthetic_output.csv
```

For a fully pinned environment, use the generated `requirements-lock.txt`. It records the package versions used when the lock was generated; regenerate it after intentional dependency changes.

## Repository map

```text
.
├── data/
│   ├── raw/                 # Immutable source data; never edit in place
│   ├── interim/             # Intermediate outputs
│   ├── processed/           # Analysis-ready data
│   └── synthetic/           # Fake fixtures only; safe for pipeline checks
├── docs/
│   └── preregistration.md   # Complete and timestamp before outcome analysis
├── notebooks/               # Exploratory/reproducibility notebooks
├── reports/
│   ├── figures/
│   └── tables/
├── src/
│   └── pipeline.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── requirements-lock.txt
```

## Data handling
Do not commit private, identifiable, licensed, or restricted data. Keep raw data read-only and outside Git when its licence or consent does not permit redistribution. Record source, retrieval date, checksum, and access conditions in a data log.

## Reproducibility
- Use a fixed random seed where randomness is involved.
- Record Python and package versions.
- Run `pytest -q` before analysis.
- Save analysis outputs and report the exact commit hash used.
- Do not change the preregistered primary outcome or analysis after seeing results without documenting the deviation.

## GitHub
Create an empty GitHub repository, then from this folder run:

```bash
git init
git add .
git commit -m "Initial preregistered research scaffold"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

Replace the remote URL with your repository URL. Never add API keys, credentials, private datasets, or `.env` files.
