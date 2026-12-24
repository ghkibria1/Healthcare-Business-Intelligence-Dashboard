-- Healthcare BI portfolio project (SQLite-compatible SQL)
-- Load data/healthcare_encounters.csv into a table named healthcare_encounters.
-- Example with SQLite CLI:
-- .mode csv
-- .import --skip 1 data/healthcare_encounters.csv healthcare_encounters

-- 1. Monthly encounter volume
SELECT substr(visit_date, 1, 7) AS month,
       COUNT(*) AS total_encounters
FROM healthcare_encounters
GROUP BY month
ORDER BY month;

-- 2. Department operational performance
SELECT department,
       COUNT(*) AS encounters,
       ROUND(AVG(waiting_time_minutes), 1) AS avg_wait_minutes,
       ROUND(AVG(length_of_stay_days), 1) AS avg_length_of_stay_days,
       ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM healthcare_encounters
GROUP BY department
ORDER BY encounters DESC;

-- 3. Admission rate by department
SELECT department,
       COUNT(*) AS encounters,
       ROUND(100.0 * SUM(CASE WHEN admitted = 'Yes' THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS admission_rate_pct
FROM healthcare_encounters
GROUP BY department;

-- 4. 30-day readmission indicator among admitted encounters
SELECT department,
       SUM(CASE WHEN admitted = 'Yes' THEN 1 ELSE 0 END) AS admitted_encounters,
       ROUND(100.0 * SUM(CASE WHEN readmitted_30d = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(SUM(CASE WHEN admitted = 'Yes' THEN 1 ELSE 0 END), 0), 1)
             AS readmission_indicator_pct
FROM healthcare_encounters
GROUP BY department;

-- 5. Total charges by department
SELECT department,
       ROUND(SUM(total_charge_gbp), 2) AS total_charges_gbp,
       ROUND(AVG(total_charge_gbp), 2) AS avg_charge_gbp
FROM healthcare_encounters
GROUP BY department
ORDER BY total_charges_gbp DESC;
