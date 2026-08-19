# Predictive Analytics of Student Performance

This repository contains the **data and executable Jupyter notebooks** supporting research on the analysis, prediction, and clustering of student learning trajectories. It is organised to make the reported workflow understandable, reproducible, and straightforward to review.

The principal study develops a multi-method approach that combines feature engineering, logistic regression for academic-risk classification, linear regression for final-score forecasting, and clustering of students with similar performance patterns. In the reported historical dataset, the binary pass/fail prediction was correct in 90% of cases and individual assessment prediction in 70% of cases.[^1]

> **Research use.** The repository contains de-identified educational data and research code. It is intended for scientific review, replication, and educational use; it is **not** a production system for high-stakes automated decisions about students.

## Repository map

| Directory | Contents | Purpose |
|---|---|---|
| [`notebooks/`](notebooks/) | Four rendered Jupyter notebooks | Reproducible analyses grouped by research question |
| [`data/processed/`](data/processed/) | De-identified CSV datasets | Inputs used by the notebooks |
| [`data/source/`](data/source/) | Legacy score workbook | Source-format material retained for traceability |
| [`data/README.md`](data/README.md) | Data dictionary and governance note | Dataset provenance, fields, and limitations |
| [`requirements.txt`](requirements.txt) | Python dependency specification | Reproducible local environment |
| [`CITATION.cff`](CITATION.cff) | Citation metadata | Machine-readable reference for the principal article |

## Notebooks

Each notebook is stored in the standard **nbformat 4.5** format with Python 3 metadata and preserved outputs. They can be opened directly on GitHub or launched locally after installing the dependencies.

| Notebook | Research task | Open |
|---|---|---|
| `01_predictive_analytics_jra_mathedu.ipynb` | Exploratory analysis, feature engineering, logistic regression, linear regression, and k-means clustering for the principal article | [Open notebook](notebooks/01_predictive_analytics_jra_mathedu.ipynb) |
| `02_learning_trajectory_large_systems.ipynb` | Score dynamics, examination-outcome prediction, and DBSCAN learning-trajectory clustering | [Open notebook](notebooks/02_learning_trajectory_large_systems.ipynb) |
| `03_semester_score_forecast_mlsd24.ipynb` | Time-series transformation, regression forecasting, normalisation, and synthetic-data experiments | [Open notebook](notebooks/03_semester_score_forecast_mlsd24.ipynb) |
| `04_lms_analysis_and_learning_trajectory_clustering.ipynb` | Coursework completion, missingness, associations, distributions, and clustering in LMS exports | [Open notebook](notebooks/04_lms_analysis_and_learning_trajectory_clustering.ipynb) |

## Reproduce the analyses

Use Python 3.10 or later. The paths in the notebooks are relative to the `notebooks/` directory, so run them from that directory or open them in Jupyter from the repository root.

```bash
git clone https://github.com/avladova/Student-performance-prediction.git
cd Student-performance-prediction
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Open a notebook from the `notebooks/` directory. To execute it non-interactively from the repository root, run:

```bash
jupyter nbconvert --to notebook --execute \
  --ExecutePreprocessor.timeout=300 \
  --output executed.ipynb \
  notebooks/01_predictive_analytics_jra_mathedu.ipynb
```

## Methodological scope

The research addresses four connected tasks: preparing and normalising assessment data; identifying students at academic risk; forecasting final academic performance; and detecting groups with similar learning trajectories. The feature set includes normalised activity scores and changes in performance over the semester, which make the temporal development of student performance explicit.[^1]

The included notebooks are demonstration and reproducibility materials. Model results can vary when the train/test split, random state, dependencies, or input data change. They should be interpreted alongside the published methodology rather than as a universal benchmark.

## Data governance and limitations

The processed datasets exclude direct identifiers that were present in raw LMS exports, including email addresses and full names. They remain educational records and must be handled responsibly. Do not attempt to re-identify students, combine the data with external sources, or use the materials to make consequential decisions about individual students. See the [data documentation](data/README.md) before reuse.

## How to cite

If you use the principal methodology or its implementation, please cite:

> Vladova, A. Y., & Borchyk, K. M. (2024). *Predictive analytics of student performance: Multi-method and code*. Journal of Research and Advances in Mathematics Education, 9(4). https://doi.org/10.23917/jramathedu.v9i4.4643

Citation metadata is also available in [`CITATION.cff`](CITATION.cff).

## Reference

[^1]: Vladova, A. Y., & Borchyk, K. M. (2024). *Predictive analytics of student performance: Multi-method and code*. *Journal of Research and Advances in Mathematics Education, 9*(4). [https://doi.org/10.23917/jramathedu.v9i4.4643](https://doi.org/10.23917/jramathedu.v9i4.4643)
