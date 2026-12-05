# Preregistration

> **Important:** Complete and timestamp this document before accessing outcome data or running outcome analyses. Replace every `[TODO]`. If a field is not applicable, explain why rather than silently deleting it.

## 1. Study identity
- **Study title:** [TODO]
- **Version/date:** [TODO]
- **Researcher(s):** [TODO]
- **Protocol status:** Draft / Frozen
- **Registration location and timestamp:** [TODO]

## 2. Research question and rationale
- **Research question:** [TODO]
- **Background/rationale:** [TODO]
- **Primary estimand:** [TODO: the precise quantity the study aims to estimate]

## 3. PEO(C) / study design
- **Population:** [Define target population, setting, eligibility and unit of analysis]
- **Exposure/intervention:** [Define treatment/exposure, measurement and timing]
- **Comparator:** [Define control/reference condition]
- **Outcome:** [Define primary outcome, operational measure, units and measurement source]
- **Observation window:** [Start/end or follow-up duration; justify]
- **Study design:** [Randomized / observational / quasi-experimental / other]
- **Assignment/measurement unit:** [TODO]

## 4. Hypotheses
- **Primary null hypothesis (H0):** [TODO]
- **Primary alternative hypothesis (H1):** [TODO; directional or non-directional]
- **Secondary hypotheses:** [TODO or none]
- **Significance level and sidedness:** [TODO]

## 5. Data sources and sample
- **Source(s), owner and access method:** [TODO]
- **Collection/retrieval dates:** [TODO]
- **Planned sample size:** [TODO]
- **Sample-size/power rationale:** [TODO; assumptions and method]
- **Sampling method:** [TODO]

## 6. Inclusion and exclusion rules
List deterministic rules, in the order they will be applied.
1. **Include:** [TODO]
2. **Exclude:** [TODO]
3. **Duplicates:** [TODO]
4. **Missing or invalid values:** [TODO]
5. **Outliers:** [TODO; do not remove solely because they are inconvenient]
6. **Post-baseline exclusions / attrition:** [TODO]

## 7. Variables and transformations
| Variable | Role | Operational definition | Transformation / units |
|---|---|---|---|
| [TODO] | Exposure | [TODO] | [TODO] |
| [TODO] | Outcome | [TODO] | [TODO] |
| [TODO] | Covariate | [TODO] | [TODO] |

Specify coding, scaling, normalization, imputation, winsorization, derived variables, time windows and any transformation order. State which transformations are fitted on training data only, if applicable.

## 8. Statistical analysis plan
- **Descriptive statistics/plots:** [TODO]
- **Primary model or test:** [Name, formula, assumptions, covariates]
- **Secondary analyses:** [TODO]
- **Missing-data method:** [TODO]
- **Multiple-comparison correction:** [TODO / not applicable with rationale]
- **Software and version:** [TODO]

## 9. Effect sizes and uncertainty
- **Primary effect size:** [e.g., mean difference, risk ratio, odds ratio, regression coefficient]
- **Scale and interpretation:** [TODO]
- **Confidence interval:** [e.g., 95%; method]
- **Practical/clinical significance threshold:** [TODO / not applicable with rationale]

## 10. Robustness and sensitivity checks
Pre-specify checks, not selected after seeing results:
1. [Alternative reasonable model/specification]
2. [Alternative missing-data or outlier handling]
3. [Subgroup / alternative window / placebo check, if justified]
4. [Assumption diagnostics]

## 11. Deviations and stopping
- **Stopping rule:** [TODO]
- **Unblinding rule:** [When outcome data may be inspected]
- **Permitted exploratory analyses:** Clearly label as exploratory.
- **Deviation log:** Record date, change, reason, whether results were already seen, and impact.

## 12. Reproducibility and governance
- **Repository URL and commit:** [TODO]
- **Environment lockfile:** `requirements-lock.txt`
- **Random seeds:** [TODO]
- **Data privacy/licence/consent:** [TODO]
- **Data and code availability:** [TODO]
- **Expected output contracts:** See `tests/test_pipeline.py`; update these to match the final study plan.

## 13. Sign-off
- Researcher: [Name / date]
- Reviewer (if applicable): [Name / date]
