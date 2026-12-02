# SpaceX Falcon 9 Landing Prediction — Results Summary

## Executive Summary
The historical IBM modelling sample contains 90 Falcon 9 launches, with 60 successful landings (66.67%) under the lab definition, which includes True Ocean outcomes. All four baseline models tie at 83.33% held-out accuracy. The decision tree has the highest cross-validation accuracy (87.68%); this does not establish a statistically superior test model.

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


### FlightNumber vs LaunchSite
Evidence: outputs/charts/FlightNumber_vs_LaunchSite.png; notebook 05. Ranges and rates:

| LaunchSite   |   launches |   success_rate |   minimum |   maximum |
|:-------------|-----------:|---------------:|----------:|----------:|
| CCAFS SLC 40 |         55 |       0.6      |         1 |        90 |
| KSC LC 39A   |         22 |       0.772727 |        27 |        88 |
| VAFB SLC 4E  |         13 |       0.769231 |         4 |        66 |

Observed FlightNumber ranges differ by LaunchSite. Rate comparisons depend on sample composition; these plots do not isolate an independent effect.

### PayloadMass vs LaunchSite
Evidence: outputs/charts/PayloadMass_vs_LaunchSite.png; notebook 05. Ranges and rates:

| LaunchSite   |   launches |   success_rate |   minimum |   maximum |
|:-------------|-----------:|---------------:|----------:|----------:|
| CCAFS SLC 40 |         55 |       0.6      |       350 |     15600 |
| KSC LC 39A   |         22 |       0.772727 |      2490 |     15600 |
| VAFB SLC 4E  |         13 |       0.769231 |       475 |      9600 |

Observed PayloadMass ranges differ by LaunchSite. Rate comparisons depend on sample composition; these plots do not isolate an independent effect.

### FlightNumber vs Orbit
Evidence: outputs/charts/FlightNumber_vs_Orbit.png; notebook 05. Ranges and rates:

| Orbit   |   launches |   success_rate |   minimum |   maximum |
|:--------|-----------:|---------------:|----------:|----------:|
| ES-L1   |          1 |       1        |        13 |        13 |
| GEO     |          1 |       1        |        83 |        83 |
| GTO     |         27 |       0.518519 |         5 |        71 |
| HEO     |          1 |       1        |        49 |        49 |
| ISS     |         21 |       0.619048 |         3 |        79 |
| LEO     |          7 |       0.714286 |         1 |        44 |
| MEO     |          3 |       0.666667 |        61 |        90 |
| PO      |          9 |       0.666667 |         4 |        62 |
| SO      |          1 |       0        |        73 |        73 |
| SSO     |          5 |       1        |        37 |        85 |
| VLEO    |         14 |       0.857143 |        65 |        89 |

Observed FlightNumber ranges differ by Orbit. Rate comparisons depend on sample composition; these plots do not isolate an independent effect.

### PayloadMass vs Orbit
Evidence: outputs/charts/PayloadMass_vs_Orbit.png; notebook 05. Ranges and rates:

| Orbit   |   launches |   success_rate |   minimum |   maximum |
|:--------|-----------:|---------------:|----------:|----------:|
| ES-L1   |          1 |       1        |    570    |    570    |
| GEO     |          1 |       1        |   6104.96 |   6104.96 |
| GTO     |         27 |       0.518519 |   3000    |   7076    |
| HEO     |          1 |       1        |    350    |    350    |
| ISS     |         21 |       0.619048 |    677    |  12259    |
| LEO     |          7 |       0.714286 |    525    |   6104.96 |
| MEO     |          3 |       0.666667 |   3681    |   4400    |
| PO      |          9 |       0.666667 |    500    |   9600    |
| SO      |          1 |       0        |   6104.96 |   6104.96 |
| SSO     |          5 |       1        |    475    |   4000    |
| VLEO    |         14 |       0.857143 |  13620    |  15600    |

Observed PayloadMass ranges differ by Orbit. Rate comparisons depend on sample composition; these plots do not isolate an independent effect.

### Success Rate vs Orbit Type
Evidence: outputs/metrics/insight_Orbit.csv; notebook 05.

| Orbit   |   count |   sum |     mean |
|:--------|--------:|------:|---------:|
| ES-L1   |       1 |     1 | 1        |
| GEO     |       1 |     1 | 1        |
| GTO     |      27 |    14 | 0.518519 |
| HEO     |       1 |     1 | 1        |
| ISS     |      21 |    13 | 0.619048 |
| LEO     |       7 |     5 | 0.714286 |
| MEO     |       3 |     2 | 0.666667 |
| PO      |       9 |     6 | 0.666667 |
| SO      |       1 |     0 | 0        |
| SSO     |       5 |     5 | 1        |
| VLEO    |      14 |    12 | 0.857143 |

### Yearly Launch Success Trend
Evidence: outputs/metrics/yearly_success.csv; notebook 05.

|   Year |   count |     mean |
|-------:|--------:|---------:|
|   2010 |       1 | 0        |
|   2012 |       1 | 0        |
|   2013 |       3 | 0        |
|   2014 |       6 | 0.333333 |
|   2015 |       6 | 0.333333 |
|   2016 |       8 | 0.625    |
|   2017 |      18 | 0.833333 |
|   2018 |      18 | 0.611111 |
|   2019 |      10 | 0.9      |
|   2020 |      19 | 0.842105 |

### Booster Reuse
Evidence: outputs/metrics/insight_Reused.csv; notebook 05.

| Reused   |   count |   sum |     mean |
|:---------|--------:|------:|---------:|
| False    |      53 |    31 | 0.584906 |
| True     |      37 |    29 | 0.783784 |

### Launch Site Comparison
Evidence: outputs/metrics/insight_LaunchSite.csv; notebook 05.

| LaunchSite   |   count |   sum |     mean |
|:-------------|--------:|------:|---------:|
| CCAFS SLC 40 |      55 |    33 | 0.6      |
| KSC LC 39A   |      22 |    17 | 0.772727 |
| VAFB SLC 4E  |      13 |    10 | 0.769231 |

### Additional interpretations
Yearly rate changes from 0.00% in 2010 to 84.21% in 2020; the trajectory is not necessarily monotonic. Reuse and site comparisons above are three additional descriptive analyses together with yearly progression. Reuse is selected by prior survival; launch site also reflects orbit and vehicle generation. Neither association is a causal estimate. High rates in small orbit groups are particularly uncertain.

Charts: outputs/charts/yearly_success.png and outputs/charts/success_by_orbit.png.

## SQL Results
Ten original tasks executed using SQLite via sqlite3 (avoids obsolete SQLAlchemy/IPython magic incompatibilities). Full queries, CSV tables and PNG tables are under outputs/sql.

## Query 1
```sql
SELECT DISTINCT Launch_Site FROM SPACEXTABLE
```
| Launch_Site   |
|:--------------|
| CCAFS LC-40   |
| VAFB SLC-4E   |
| KSC LC-39A    |
| CCAFS SLC-40  |

## Query 2
```sql
SELECT * FROM SPACEXTABLE WHERE Launch_Site LIKE 'CCA%' LIMIT 5
```
| Date       | Time (UTC)   | Booster_Version   | Launch_Site   | Payload                                                       |   PAYLOAD_MASS__KG_ | Orbit     | Customer        | Mission_Outcome   | Landing_Outcome     |
|:-----------|:-------------|:------------------|:--------------|:--------------------------------------------------------------|--------------------:|:----------|:----------------|:------------------|:--------------------|
| 2010-06-04 | 18:45:00     | F9 v1.0  B0003    | CCAFS LC-40   | Dragon Spacecraft Qualification Unit                          |                   0 | LEO       | SpaceX          | Success           | Failure (parachute) |
| 2010-12-08 | 15:43:00     | F9 v1.0  B0004    | CCAFS LC-40   | Dragon demo flight C1, two CubeSats, barrel of Brouere cheese |                   0 | LEO (ISS) | NASA (COTS) NRO | Success           | Failure (parachute) |
| 2012-05-22 | 7:44:00      | F9 v1.0  B0005    | CCAFS LC-40   | Dragon demo flight C2                                         |                 525 | LEO (ISS) | NASA (COTS)     | Success           | No attempt          |
| 2012-10-08 | 0:35:00      | F9 v1.0  B0006    | CCAFS LC-40   | SpaceX CRS-1                                                  |                 500 | LEO (ISS) | NASA (CRS)      | Success           | No attempt          |
| 2013-03-01 | 15:10:00     | F9 v1.0  B0007    | CCAFS LC-40   | SpaceX CRS-2                                                  |                 677 | LEO (ISS) | NASA (CRS)      | Success           | No attempt          |

## Query 3
```sql
SELECT SUM(PAYLOAD_MASS__KG_) AS total_payload_kg FROM SPACEXTABLE WHERE Customer='NASA (CRS)'
```
|   total_payload_kg |
|-------------------:|
|              45596 |

## Query 4
```sql
SELECT AVG(PAYLOAD_MASS__KG_) AS average_payload_kg FROM SPACEXTABLE WHERE Booster_Version='F9 v1.1'
```
|   average_payload_kg |
|---------------------:|
|               2928.4 |

## Query 5
```sql
SELECT MIN(Date) AS first_ground_success FROM SPACEXTABLE WHERE Landing_Outcome='Success (ground pad)'
```
| first_ground_success   |
|:-----------------------|
| 2015-12-22             |

## Query 6
```sql
SELECT DISTINCT Booster_Version FROM SPACEXTABLE WHERE Landing_Outcome='Success (drone ship)' AND PAYLOAD_MASS__KG_ > 4000 AND PAYLOAD_MASS__KG_ < 6000
```
| Booster_Version   |
|:------------------|
| F9 FT B1022       |
| F9 FT B1026       |
| F9 FT  B1021.2    |
| F9 FT  B1031.2    |

## Query 7
```sql
SELECT Mission_Outcome, COUNT(*) AS missions FROM SPACEXTABLE GROUP BY Mission_Outcome
```
| Mission_Outcome                  |   missions |
|:---------------------------------|-----------:|
| Failure (in flight)              |          1 |
| Success                          |         98 |
| Success                          |          1 |
| Success (payload status unclear) |          1 |

## Query 8
```sql
SELECT Booster_Version, PAYLOAD_MASS__KG_ FROM SPACEXTABLE WHERE PAYLOAD_MASS__KG_=(SELECT MAX(PAYLOAD_MASS__KG_) FROM SPACEXTABLE)
```
| Booster_Version   |   PAYLOAD_MASS__KG_ |
|:------------------|--------------------:|
| F9 B5 B1048.4     |               15600 |
| F9 B5 B1049.4     |               15600 |
| F9 B5 B1051.3     |               15600 |
| F9 B5 B1056.4     |               15600 |
| F9 B5 B1048.5     |               15600 |
| F9 B5 B1051.4     |               15600 |
| F9 B5 B1049.5     |               15600 |
| F9 B5 B1060.2     |               15600 |
| F9 B5 B1058.3     |               15600 |
| F9 B5 B1051.6     |               15600 |
| F9 B5 B1060.3     |               15600 |
| F9 B5 B1049.7     |               15600 |

## Query 9
```sql
SELECT substr(Date,6,2) AS month, Landing_Outcome, Booster_Version, Launch_Site FROM SPACEXTABLE WHERE substr(Date,1,4)='2015' AND Landing_Outcome='Failure (drone ship)'
```
|   month | Landing_Outcome      | Booster_Version   | Launch_Site   |
|--------:|:---------------------|:------------------|:--------------|
|      01 | Failure (drone ship) | F9 v1.1 B1012     | CCAFS LC-40   |
|      04 | Failure (drone ship) | F9 v1.1 B1015     | CCAFS LC-40   |

## Query 10
```sql
SELECT Landing_Outcome, COUNT(*) AS count FROM SPACEXTABLE WHERE Date BETWEEN '2010-06-04' AND '2017-03-20' GROUP BY Landing_Outcome ORDER BY count DESC
```
| Landing_Outcome        |   count |
|:-----------------------|--------:|
| No attempt             |      10 |
| Success (drone ship)   |       5 |
| Failure (drone ship)   |       5 |
| Success (ground pad)   |       3 |
| Controlled (ocean)     |       3 |
| Uncontrolled (ocean)   |       2 |
| Failure (parachute)    |       2 |
| Precluded (drone ship) |       1 |

## Interactive Visual Analytics Methodology and Folium Results
Folium renders site coordinates, green/red outcomes, overlapping launch clusters and proximity lines. Marker clustering handles launches sharing coordinates. The sites are coastal rather than equatorial. HTML maps are in outputs/maps; actual Chromium screenshots are in outputs/screenshots/map_*.png. Distances use the notebook haversine formula, R=6373 km.

| feature                          |   latitude |   longitude |   distance_km |
|:---------------------------------|-----------:|------------:|--------------:|
| IBM illustrative coastline point |    28.5637 |    -80.5716 |      0.579758 |

| feature     | name       |   latitude |   longitude |   distance_km |    osm_id |
|:------------|:-----------|-----------:|------------:|--------------:|----------:|
| road        | service    |    28.5622 |    -80.5768 |     0.0557662 |  10766742 |
| railway     | railway    |    28.5619 |    -80.5774 |     0.0459453 |  96332348 |
| coastline   | coastline  |    28.5655 |    -80.5683 |     0.950844  |  22322002 |
| city_center | Titusville |    28.6126 |    -80.808  |    23.2075    | 153999270 |
Coordinates obtained from OpenStreetMap API bounded extracts after Overpass failures, not manually clicked. Modern map features do not establish historical infrastructure conditions. Distances are to sampled geometry vertices / place centers, not guaranteed closest infrastructure points or city boundaries. Search is bounded. Source: reports/geography_source.json.

## Plotly Dash Results
The dashboard uses its own earlier IBM sample. The all-site pie counts successful landings, not success rates. The selected-site pie counts both outcomes. The slider filters payload inclusively and the scatter colors booster generations.

| Launch Site   |   count |   sum |     mean |
|:--------------|--------:|------:|---------:|
| CCAFS LC-40   |      26 |     7 | 0.269231 |
| CCAFS SLC-40  |       7 |     3 | 0.428571 |
| KSC LC-39A    |      13 |    10 | 0.769231 |
| VAFB SLC-4E   |      10 |     4 | 0.4      |

Most successes: KSC LC-39A. Evidence: outputs/metrics/dashboard_tests.json; browser_tests.json. Screenshots: dashboard_all_sites.png, dashboard_best_site.png, dashboard_individual_site.png, dashboard_payload_scatter.png in outputs/screenshots.

## Predictive Analysis
IBM protocol: 80/20 split, random_state=2, 10-fold GridSearchCV, original grids. Decision-tree auto is mapped to sqrt (historically equivalent), keeping duplicate grid entries; tree seed 2 was added.

| model               |   cv_accuracy |   test_accuracy |   precision |   recall |       f1 |
|:--------------------|--------------:|----------------:|------------:|---------:|---------:|
| Logistic Regression |      0.846429 |        0.833333 |         0.8 |        1 | 0.888889 |
| SVM                 |      0.848214 |        0.833333 |         0.8 |        1 | 0.888889 |
| Decision Tree       |      0.876786 |        0.833333 |         0.8 |        1 | 0.888889 |
| KNN                 |      0.848214 |        0.833333 |         0.8 |        1 | 0.888889 |

### Logistic Regression
Best parameters: `{"C": 0.01, "penalty": "l2", "solver": "lbfgs"}`

Confusion matrix, rows=true and columns=predicted, labels [0,1]:

|          |   Predicted 0 |   Predicted 1 |
|:---------|--------------:|--------------:|
| Actual 0 |             3 |             3 |
| Actual 1 |             0 |            12 |

### SVM
Best parameters: `{"C": 1.0, "gamma": 0.03162277660168379, "kernel": "sigmoid"}`

Confusion matrix, rows=true and columns=predicted, labels [0,1]:

|          |   Predicted 0 |   Predicted 1 |
|:---------|--------------:|--------------:|
| Actual 0 |             3 |             3 |
| Actual 1 |             0 |            12 |

### Decision Tree
Best parameters: `{"criterion": "gini", "max_depth": 8, "max_features": "sqrt", "min_samples_leaf": 2, "min_samples_split": 10, "splitter": "best"}`

Confusion matrix, rows=true and columns=predicted, labels [0,1]:

|          |   Predicted 0 |   Predicted 1 |
|:---------|--------------:|--------------:|
| Actual 0 |             3 |             3 |
| Actual 1 |             0 |            12 |

### KNN
Best parameters: `{"algorithm": "auto", "n_neighbors": 10, "p": 1}`

Confusion matrix, rows=true and columns=predicted, labels [0,1]:

|          |   Predicted 0 |   Predicted 1 |
|:---------|--------------:|--------------:|
| Actual 0 |             3 |             3 |
| Actual 1 |             0 |            12 |

## Best Model and Limitations
All four models tie on test accuracy and F1, with 3 false positives and no false negatives in this test split. Decision tree is a CV-based candidate only. Do not select or tune on the test score. Eighteen held-out samples and correlated flights from the same core limit confidence. The baseline scales the full dataset before splitting, leaking distribution information. Lifetime ReusedCount and identifiers may introduce future information or dependence. The historical label also combines recoveries, ocean landings and non-attempts; it is not strictly commercial booster reusability.

The separate improved evaluation removes ReusedCount, Serial and LandingPad dummy columns and fits scaling inside training folds. Source payload imputation remains global; this is explicitly a residual limitation, not a claim of fully leakage-free evaluation. Temporal and core-grouped external validation remain needed.

### Separate improved evaluation
| model               | best_parameters                                                                                                                                                               |   cv_accuracy |   test_accuracy |   precision |   recall |       f1 | confusion_matrix   |
|:--------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------:|----------------:|------------:|---------:|---------:|:-------------------|
| Logistic Regression | {'model__C': 0.01, 'model__penalty': 'l2', 'model__solver': 'lbfgs'}                                                                                                          |      0.846429 |        0.833333 |         0.8 |        1 | 0.888889 | [[3, 3], [0, 12]]  |
| SVM                 | {'model__C': 31.622776601683793, 'model__gamma': 0.001, 'model__kernel': 'rbf'}                                                                                               |      0.860714 |        0.833333 |         0.8 |        1 | 0.888889 | [[3, 3], [0, 12]]  |
| Decision Tree       | {'model__criterion': 'gini', 'model__max_depth': 4, 'model__max_features': 'sqrt', 'model__min_samples_leaf': 2, 'model__min_samples_split': 10, 'model__splitter': 'random'} |      0.875    |        0.833333 |         0.8 |        1 | 0.888889 | [[3, 3], [0, 12]]  |
| KNN                 | {'model__algorithm': 'auto', 'model__n_neighbors': 7, 'model__p': 2}                                                                                                          |      0.8625   |        0.833333 |         0.8 |        1 | 0.888889 | [[3, 3], [0, 12]]  |

## Conclusion
Landing success is associated with launch experience, mission profile and vehicle reuse in this historical sample. The classifier provides an educational baseline, not reliable forecasts for modern launch populations. Preserve ties and leakage limitations when preparing the final presentation.

## Notebook Links
- [01_data_collection_api.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/01_data_collection_api.ipynb)
- [02_web_scraping.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/02_web_scraping.ipynb)
- [03_data_wrangling.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/03_data_wrangling.ipynb)
- [04_eda_sql.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/04_eda_sql.ipynb)
- [05_eda_visualization.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/05_eda_visualization.ipynb)
- [06_folium_analysis.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/06_folium_analysis.ipynb)
- [07_machine_learning.ipynb](https://github.com/komekouassiothniel-gif/IBM-Data-Science-Capstone-SpaceX/blob/main/notebooks/07_machine_learning.ipynb)