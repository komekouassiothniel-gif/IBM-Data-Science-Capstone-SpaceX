# SpaceX Falcon 9 Landing Prediction

## Project Overview
Executed IBM Data Science capstone with original lab instructions, historical sources, reproducible outputs and a tested Dash application.

## Business Problem
Study first-stage landing success as one input to reuse economics. This project does not estimate launch prices.

## Project Objectives
Collect and clean launch data; investigate SQL, visual and geographic patterns; compare four classifiers; document limitations.

## Dataset Description
IBM historical modelling sample: 90 launches, 60 positive labels. API, Wikipedia, SQL, geographic and dashboard datasets have different scopes; they must not be treated as interchangeable. See reports/source_manifest.json.

## Methodology
Historical API lookup → scraping → label construction → SQL and visual EDA → Folium and Dash → 10-fold model tuning and held-out evaluation. Original IBM baseline and leakage-aware evaluation are reported separately.

## Technologies Used
Python, pandas, NumPy, Requests, BeautifulSoup, SQLite, Matplotlib, seaborn, Folium, Plotly Dash, scikit-learn, Jupyter/nbclient and Playwright.

## Repository Structure
- notebooks/: seven executed labs
- data/raw/ and data/processed/: local downloaded and derived datasets (excluded from Git)
- dashboard/: runnable Dash app
- outputs/: charts, maps, screenshots, SQL and metrics
- reports/: traceable findings, source and execution records, grading checklist
- scripts/: downloads, execution, tests and reporting

## Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py
python scripts/fetch_geography.py
```
The pinned environment was executed with Python 3.14. For browser tests, install Chromium with `playwright install chromium`.

## Notebook Execution
```bash
python scripts/execute_notebooks.py
```
Run from the repository root. Each notebook uses a clean kernel and saves actual outputs. Failures remain visible in reports/execution.json.

## Dashboard Execution
```bash
python dashboard/spacex_dash_app.py
```
Open http://127.0.0.1:8050. Run `python scripts/test_dashboard.py` and `python scripts/capture_browser.py` while the server runs.

## Key Findings
Historical landing success rate: 66.67%. Dashboard site with the most successful landings: KSC LC-39A. See reports/results_summary.md for scopes and supporting tables.

## Machine Learning Results
| model               |   cv_accuracy |   test_accuracy |       f1 |
|:--------------------|--------------:|----------------:|---------:|
| Logistic Regression |      0.846429 |        0.833333 | 0.888889 |
| SVM                 |      0.848214 |        0.833333 | 0.888889 |
| Decision Tree       |      0.876786 |        0.833333 | 0.888889 |
| KNN                 |      0.848214 |        0.833333 | 0.888889 |

All models tie on held-out accuracy. Decision tree leads CV; test superiority is not established.

## Limitations
Small historical sample, differing dataset windows, baseline pre-split scaling, possible future information in reuse counts, global source imputation and lack of temporal/grouped validation. Correlation is not causation. Refer to the separate improved evaluation in notebook 07.

## Conclusion
All numerical conclusions should be read with their dataset scope and validation limits. The final presentation PDF is a separate deliverable and is not supplied here.

## Data Sources and Credits
IBM Skills Network lab authors retain their copyright; original attributions are preserved. Historical SpaceX responses and IBM CSV URLs are recorded with hashes in reports/source_manifest.json. Wikipedia revision 1027686922: https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922 (Wikimedia attribution/share-alike terms apply). Map tiles and geographic data: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright.

Raw and processed source datasets are not redistributed because a general redistribution grant for the IBM files was not established. Download scripts retrieve them from the original providers; availability and their terms remain applicable. This repository does not grant a new license over IBM notebook content. Reports, aggregate results and required notebook outputs are retained for the course submission.
