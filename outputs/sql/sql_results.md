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