# Data documentation

This directory separates the analysis-ready files from a legacy source-format workbook. The notebooks use only the files in [`processed/`](processed/), with paths relative to the `notebooks/` directory.

## Files

| File | Used by | Contents | Notes |
|---|---|---|---|
| `processed/article_scores.csv` | Notebook 01 | Compact score table with sequential assessment components, examination score, total score, and a pseudonymous index | Reproduction data for the principal multi-method workflow |
| `processed/course_performance_merged.csv` | Notebooks 02–03 | Course-performance data with two assessment periods, examination result, total result, retake flag, and pseudonymous index | Used for trajectory and forecasting demonstrations |
| `processed/lms_english_anonymized.csv` | Notebook 04 | De-identified English-language LMS activity and assessment export | Direct email-address field removed |
| `processed/lms_russian_anonymized.csv` | Notebook 04 | De-identified Russian-language LMS activity and assessment export | Direct full-name field removed |
| `source/scores_legacy.xls` | Reference only | Original spreadsheet-format score file | Retained for source-format traceability; not read by the notebooks |

## Data dictionary

The score tables use the following recurring field groups. The exact fields differ by course and LMS export, therefore users should inspect the header row before adapting the workflow to another dataset.

| Field group | Examples | Analytical role |
|---|---|---|
| Pseudonymous identifier | `Index` | Keeps records distinct without publishing a direct identifier |
| Student attributes | `Sex`, `Group` | Descriptive or grouping variables where present |
| Component assessments | `Campus work`, `Programming skills`, `Activity`, `Test`, `Project`, `Homework`, `Classroom test` | Inputs used to characterise engagement and performance during the semester |
| Milestone assessments | `Attestation 1`, `Attestation 2`, mid-semester and final LMS quizzes | Measures of performance at successive time points |
| Outcomes | `Exam`, `Total`, `Course total`, `Итог` | Targets or evaluation measures for prediction and descriptive analysis |
| Administrative markers | `Retake`, completion time, course-download information | Contextual variables; use only where appropriate to the research question |

## Privacy and responsible reuse

The two LMS exports were transformed before inclusion in `processed/`: the direct `Email address` field was removed from the English-language file and the direct `ФИО` field was removed from the Russian-language file. The notebooks are configured to tolerate the absence of the removed email field.

De-identification does not eliminate all risks. Learning records may still be sensitive when combined with external information or small groups. Do not attempt re-identification, do not redistribute the files without a legal and ethical review, and do not use the notebooks to make high-stakes or solely automated decisions about students.

## Reproducibility note

The notebooks include saved visual outputs for immediate review on GitHub. Re-running a notebook may change fitted models and visualisations because some workflows use random train/test splits or clustering initialisation. For an exact replication, record the package versions, operating system, and random seeds used for the execution.
