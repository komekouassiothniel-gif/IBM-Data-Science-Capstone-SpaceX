# Execution report

| notebook                     | status   |   seconds |   code_cells |
|:-----------------------------|:---------|----------:|-------------:|
| 01_data_collection_api.ipynb | PASS     |  35.4219  |           30 |
| 02_web_scraping.ipynb        | PASS     |   5.55757 |           16 |
| 03_data_wrangling.ipynb      | PASS     |   1.56258 |           16 |
| 04_eda_sql.ipynb             | PASS     |   5.65377 |           21 |
| 05_eda_visualization.ipynb   | PASS     |  10.9782  |           16 |
| 06_folium_analysis.ipynb     | PASS     |   3.29428 |           24 |
| 07_machine_learning.ipynb    | PASS     | 148.482   |           34 |

## Adjustments and issues
- Empty remote repository cloned; original files copied without modification.
- Python dependencies installed in isolated .venv; exact versions pinned.
- SQLite standard driver replaces obsolete magic/SQLAlchemy setup.
- DecisionTree auto mapped to sqrt; seed 2 added. Logistic penalty deprecation warnings retained.
- First Dash URL returned 404; corrected to IBM datasets path.
- Overpass first returned 406, mirror returned 504; final geography status is in results_summary.md.
- Browser checks inspect actual rendered charts; no synthetic screenshots.
- All notebook kernels are isolated; no allow_errors execution.
- Final presentation/PDF is deliberately not marked complete.

- Final schema validation repaired legacy markdown-only outputs fields and upgraded notebooks to nbformat 4.5 without changing code outputs.
- Final quality checks: seven notebooks validated, zero stored error outputs; 12 chart PNGs, five map HTMLs, four dashboard screenshots, five map screenshots, ten SQL queries. See quality_checks.json.
- OSM API bounded extracts completed road, rail, coast and Titusville distances after Overpass failures.

- GitHub publication succeeded on main without force; remote SHA and seven notebook URLs verified (reports/github_verification.json).
