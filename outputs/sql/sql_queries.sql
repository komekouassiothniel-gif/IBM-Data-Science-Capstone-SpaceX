SELECT DISTINCT Launch_Site FROM SPACEXTABLE;

SELECT * FROM SPACEXTABLE WHERE Launch_Site LIKE 'CCA%' LIMIT 5;

SELECT SUM(PAYLOAD_MASS__KG_) AS total_payload_kg FROM SPACEXTABLE WHERE Customer='NASA (CRS)';

SELECT AVG(PAYLOAD_MASS__KG_) AS average_payload_kg FROM SPACEXTABLE WHERE Booster_Version='F9 v1.1';

SELECT MIN(Date) AS first_ground_success FROM SPACEXTABLE WHERE Landing_Outcome='Success (ground pad)';

SELECT DISTINCT Booster_Version FROM SPACEXTABLE WHERE Landing_Outcome='Success (drone ship)' AND PAYLOAD_MASS__KG_ > 4000 AND PAYLOAD_MASS__KG_ < 6000;

SELECT Mission_Outcome, COUNT(*) AS missions FROM SPACEXTABLE GROUP BY Mission_Outcome;

SELECT Booster_Version, PAYLOAD_MASS__KG_ FROM SPACEXTABLE WHERE PAYLOAD_MASS__KG_=(SELECT MAX(PAYLOAD_MASS__KG_) FROM SPACEXTABLE);

SELECT substr(Date,6,2) AS month, Landing_Outcome, Booster_Version, Launch_Site FROM SPACEXTABLE WHERE substr(Date,1,4)='2015' AND Landing_Outcome='Failure (drone ship)';

SELECT Landing_Outcome, COUNT(*) AS count FROM SPACEXTABLE WHERE Date BETWEEN '2010-06-04' AND '2017-03-20' GROUP BY Landing_Outcome ORDER BY count DESC;
