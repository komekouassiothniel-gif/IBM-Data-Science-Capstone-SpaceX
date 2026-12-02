from pathlib import Path
import json,pandas as pd,nbformat,hashlib
R=Path(__file__).resolve().parents[1];O=R/'outputs';P=R/'reports'
df=pd.read_csv(R/'data/raw/dataset_part_2.csv');ml=json.loads((O/'metrics/ml_baseline.json').read_text());m=pd.DataFrame(ml)
base='https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX'
intro=f'''# SpaceX Falcon 9 Landing Prediction — Results Summary

## Executive Summary
The historical IBM modelling sample contains {len(df)} Falcon 9 launches, with {df.Class.sum()} successful landings ({df.Class.mean():.2%}) under the lab definition, which includes True Ocean outcomes. All four baseline models tie at {m.test_accuracy.max():.2%} held-out accuracy. The decision tree has the highest cross-validation accuracy ({m.cv_accuracy.max():.2%}); this does not establish a statistically superior test model.

## Introduction and Business Problem
Estimate first-stage landing success to inform discussion of launch reuse and cost. This is an educational retrospective classifier, not a validated price estimator. Cost figures in the preserved IBM instructions are historical context and are not current pricing evidence.

## Data Collection — SpaceX API
Requested IBM's saved launch JSON and four ID-keyed lookup files. Retained single-core, single-payload launches through 2020-11-13, extracted rocket/site/payload/core fields, filtered Falcon 9, reset flight numbers and mean-imputed payload mass. LandingPad nulls remain meaningful. No live SpaceX replacement. See notebook 01 and reports/source_manifest.json.

## Data Collection — Web Scraping
Requests retrieved Wikipedia revision 1027686922 (June 9, 2021). BeautifulSoup parsed numeric flight rows from launch tables, removed reference annotations and extracted dates, booster, payload, customer, site and outcome. Export: data/processed/spacex_web_scraped.csv. This longer historical scope is distinct from the modelling sample; it is not silently joined to it.

## Data Wrangling
Examined missingness, data types, site/orbit/outcome counts. Class=1 for True outcomes, otherwise 0. Outcome-name matching replaces fragile frequency-rank indexing. The orbit-count exercise excludes GTO as instructed; orbit visualizations retain GTO as a mission destination category. Later labs use IBM's supplied independent snapshots, not an assumption that the API output is identical.

## EDA Methodology and Visualization Results
Scatter plots use landing class as color; rates are empirical means of the binary target. Charts are saved at 240 DPI. Associations below do not demonstrate causation.
'''
sections=[intro]
for x,y in [('FlightNumber','LaunchSite'),('PayloadMass','LaunchSite'),('FlightNumber','Orbit'),('PayloadMass','Orbit')]:
 t=df.groupby(y).agg(launches=('Class','size'),success_rate=('Class','mean'),minimum=(x,'min'),maximum=(x,'max'))
 sections.append(f'### {x} vs {y}\nEvidence: outputs/charts/{x}_vs_{y}.png; notebook 05. Ranges and rates:\n\n'+t.to_markdown()+f'\n\nObserved {x} ranges differ by {y}. Rate comparisons depend on sample composition; these plots do not isolate an independent effect.')
for file,title in [('insight_Orbit','Success Rate vs Orbit Type'),('yearly_success','Yearly Launch Success Trend'),('insight_Reused','Booster Reuse'),('insight_LaunchSite','Launch Site Comparison')]:
 t=pd.read_csv(O/f'metrics/{file}.csv'); sections.append(f'### {title}\nEvidence: outputs/metrics/{file}.csv; notebook 05.\n\n'+t.to_markdown(index=False))
years=pd.read_csv(O/'metrics/yearly_success.csv')
sections.append(f"### Additional interpretations\nYearly rate changes from {years.iloc[0]['mean']:.2%} in {int(years.iloc[0]['Year'])} to {years.iloc[-1]['mean']:.2%} in {int(years.iloc[-1]['Year'])}; the trajectory is not necessarily monotonic. Reuse and site comparisons above are three additional descriptive analyses together with yearly progression. Reuse is selected by prior survival; launch site also reflects orbit and vehicle generation. Neither association is a causal estimate. High rates in small orbit groups are particularly uncertain.\n\nCharts: outputs/charts/yearly_success.png and outputs/charts/success_by_orbit.png.")
sections.append('## SQL Results\nTen original tasks executed using SQLite via sqlite3 (avoids obsolete SQLAlchemy/IPython magic incompatibilities). Full queries, CSV tables and PNG tables are under outputs/sql.\n\n'+(O/'sql/sql_results.md').read_text())
sections.append('## Interactive Visual Analytics Methodology and Folium Results\nFolium renders site coordinates, green/red outcomes, overlapping launch clusters and proximity lines. Marker clustering handles launches sharing coordinates. The sites are coastal rather than equatorial. HTML maps are in outputs/maps; actual Chromium screenshots are in outputs/screenshots/map_*.png. Distances use the notebook haversine formula, R=6373 km.\n\n'+pd.read_csv(O/'metrics/proximity.csv').to_markdown(index=False))
if (O/'metrics/osm_distances.csv').exists():sections.append(pd.read_csv(O/'metrics/osm_distances.csv').to_markdown(index=False)+'\nCoordinates obtained from OpenStreetMap API bounded extracts after Overpass failures, not manually clicked. Modern map features do not establish historical infrastructure conditions. Distances are to sampled geometry vertices / place centers, not guaranteed closest infrastructure points or city boundaries. Search is bounded. Source: reports/geography_source.json.')
else:sections.append('Limitation: road, railway and city distances are not yet validated. The IBM illustrative coast point is not a verified nearest-point solution.')
dashboard=json.loads((O/'metrics/dashboard_tests.json').read_text());sections.append('## Plotly Dash Results\nThe dashboard uses its own earlier IBM sample. The all-site pie counts successful landings, not success rates. The selected-site pie counts both outcomes. The slider filters payload inclusively and the scatter colors booster generations.\n\n'+pd.DataFrame(dashboard['site_summary']).to_markdown(index=False)+f"\n\nMost successes: {dashboard['best_site']}. Evidence: outputs/metrics/dashboard_tests.json; browser_tests.json. Screenshots: dashboard_all_sites.png, dashboard_best_site.png, dashboard_individual_site.png, dashboard_payload_scatter.png in outputs/screenshots.")
sections.append('## Predictive Analysis\nIBM protocol: 80/20 split, random_state=2, 10-fold GridSearchCV, original grids. Decision-tree auto is mapped to sqrt (historically equivalent), keeping duplicate grid entries; tree seed 2 was added.\n\n'+m[['model','cv_accuracy','test_accuracy','precision','recall','f1']].to_markdown(index=False))
for row in ml:sections.append('### '+row['model']+'\nBest parameters: `'+json.dumps(row['best_parameters'])+'`\n\nConfusion matrix, rows=true and columns=predicted, labels [0,1]:\n\n'+pd.DataFrame(row['confusion_matrix'],index=['Actual 0','Actual 1'],columns=['Predicted 0','Predicted 1']).to_markdown())
sections.append('## Best Model and Limitations\nAll four models tie on test accuracy and F1, with 3 false positives and no false negatives in this test split. Decision tree is a CV-based candidate only. Do not select or tune on the test score. Eighteen held-out samples and correlated flights from the same core limit confidence. The baseline scales the full dataset before splitting, leaking distribution information. Lifetime ReusedCount and identifiers may introduce future information or dependence. The historical label also combines recoveries, ocean landings and non-attempts; it is not strictly commercial booster reusability.\n\nThe separate improved evaluation removes ReusedCount, Serial and LandingPad dummy columns and fits scaling inside training folds. Source payload imputation remains global; this is explicitly a residual limitation, not a claim of fully leakage-free evaluation. Temporal and core-grouped external validation remain needed.')
if (O/'metrics/ml_improved.json').exists():sections.append('### Separate improved evaluation\n'+pd.DataFrame(json.loads((O/'metrics/ml_improved.json').read_text())).to_markdown(index=False))
sections.append('## Conclusion\nLanding success is associated with launch experience, mission profile and vehicle reuse in this historical sample. The classifier provides an educational baseline, not reliable forecasts for modern launch populations. Preserve ties and leakage limitations when preparing the final presentation.\n\n## Notebook Links\n'+'\n'.join(f'- [{p.name}]({base}/blob/main/notebooks/{p.name})' for p in sorted((R/'notebooks').glob('*.ipynb'))))
(P/'results_summary.md').write_text('\n\n'.join(sections))
readme=f'''# SpaceX Falcon 9 Landing Prediction

## Project Overview
Executed IBM Data Science capstone with original lab instructions, historical sources, reproducible outputs and a tested Dash application.

## Business Problem
Study first-stage landing success as one input to reuse economics. This project does not estimate launch prices.

## Project Objectives
Collect and clean launch data; investigate SQL, visual and geographic patterns; compare four classifiers; document limitations.

## Dataset Description
IBM historical modelling sample: {len(df)} launches, {df.Class.sum()} positive labels. API, Wikipedia, SQL, geographic and dashboard datasets have different scopes; they must not be treated as interchangeable. See reports/source_manifest.json.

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
Run from the repository root. Each notebook uses a clean kernel and saves actual outputs. Failures remain visible in reports/execution.json. The completion script is a one-time migration of original templates, not a command to rerun on completed notebooks.

## Dashboard Execution
```bash
python dashboard/spacex_dash_app.py
```
Open http://127.0.0.1:8050. Run `python scripts/test_dashboard.py` and `python scripts/capture_browser.py` while the server runs.

## Key Findings
Historical landing success rate: {df.Class.mean():.2%}. Dashboard site with the most successful landings: {dashboard['best_site']}. See reports/results_summary.md for scopes and supporting tables.

## Machine Learning Results
{m[['model','cv_accuracy','test_accuracy','f1']].to_markdown(index=False)}

All models tie on held-out accuracy. Decision tree leads CV; test superiority is not established.

## Limitations
Small historical sample, differing dataset windows, baseline pre-split scaling, possible future information in reuse counts, global source imputation and lack of temporal/grouped validation. Correlation is not causation. Refer to the separate improved evaluation in notebook 07.

## Conclusion
All numerical conclusions should be read with their dataset scope and validation limits. The final presentation PDF is a separate deliverable and is not supplied here.

## Data Sources and Credits
IBM Skills Network lab authors retain their copyright; original attributions are preserved. Historical SpaceX responses and IBM CSV URLs are recorded with hashes in reports/source_manifest.json. Wikipedia revision 1027686922: https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922 (Wikimedia attribution/share-alike terms apply). Map tiles and geographic data: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright.

Raw and processed source datasets are not redistributed because a general redistribution grant for the IBM files was not established. Download scripts retrieve them from the original providers; availability and their terms remain applicable. This repository does not grant a new license over IBM notebook content. Reports, aggregate results and required notebook outputs are retained for the course submission.
'''
(R/'README.md').write_text(readme)
execution=json.loads((P/'execution.json').read_text())
(P/'execution_report.md').write_text('# Execution report\n\n'+pd.DataFrame([dict(notebook=k,**v) for k,v in execution.items()]).to_markdown(index=False)+'\n\n## Adjustments and issues\n- Empty remote repository cloned; original files copied without modification.\n- Python dependencies installed in isolated .venv; exact versions pinned.\n- SQLite standard driver replaces obsolete magic/SQLAlchemy setup.\n- DecisionTree auto mapped to sqrt; seed 2 added. Logistic penalty deprecation warnings retained.\n- First Dash URL returned 404; corrected to IBM datasets path.\n- Overpass first returned 406, mirror returned 504; final geography status is in results_summary.md.\n- Browser checks inspect actual rendered charts; no synthetic screenshots.\n- All notebook kernels are isolated; no allow_errors execution.\n- Final presentation/PDF is deliberately not marked complete.\n')
criteria=['GitHub project URL','Complete PDF presentation','Executive Summary','Introduction','Data Collection — API','Data Collection — Web Scraping','Data Wrangling','EDA with Data Visualization','EDA with SQL','Interactive Visual Analytics Methodology','EDA Visualization Results','EDA SQL Results','Folium Map Results','Plotly Dash Results','Predictive Analysis, Confusion Matrix, Best Model, Conclusion and Innovative Insights']
proof=['README.md; remote verification pending','Not created: separate presentation step','reports/results_summary.md','reports/results_summary.md','notebooks/01_data_collection_api.ipynb','notebooks/02_web_scraping.ipynb','notebooks/03_data_wrangling.ipynb','notebooks/05_eda_visualization.ipynb','notebooks/04_eda_sql.ipynb','notebooks/06_folium_analysis.ipynb; dashboard/spacex_dash_app.py','outputs/charts/','outputs/sql/sql_results.md','outputs/maps/; outputs/screenshots/map_*.png','outputs/screenshots/dashboard_*.png; outputs/metrics/browser_tests.json','notebooks/07_machine_learning.ipynb; outputs/metrics/; reports/results_summary.md']
rows=[]
for i,(c,e) in enumerate(zip(criteria,proof),1):
 status='FAIL' if i==2 else 'PARTIAL' if (i==1 and not (P/'github_verification.json').exists()) or (i==13 and not (O/'metrics/osm_distances.csv').exists()) else 'PASS'
 rows.append({'Criterion':i,'Description':c,'Status':status,'Evidence':e,'Missing':'Final PDF presentation' if i==2 else 'Remote verification' if i==1 else 'Road/rail/city distances' if status=='PARTIAL' else 'No missing project evidence; slides still to be assembled'})
(P/'grading_checklist.md').write_text('# Grading evidence checklist\n\nPASS means source evidence exists, not that the final presentation has been delivered or the grader will award a point.\n\n'+pd.DataFrame(rows).to_markdown(index=False))
print('Reports generated')
