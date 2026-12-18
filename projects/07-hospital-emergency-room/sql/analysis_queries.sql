-- 07. Hospital Emergency Room Queries (SQLite compatible)
-- 1. Core ER KPIs
SELECT COUNT(patient_id) AS total_visits,
       ROUND(AVG(wait_time_min), 1) AS avg_wait_min,
       ROUND(AVG(seen_within_30m) * 100, 2) AS timely_pct,
       ROUND(AVG(is_admitted) * 100, 2) AS admission_rate_pct,
       ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM er_visits;

-- 2. Department Load & Wait Time
SELECT department_referral, COUNT(*) AS visits,
       ROUND(AVG(wait_time_min), 1) AS avg_wait_min,
       ROUND(AVG(satisfaction_score), 2) AS avg_sat,
       ROUND(AVG(is_admitted) * 100, 1) AS admit_pct
FROM er_visits
GROUP BY department_referral
ORDER BY avg_wait_min DESC;

-- 3. Age Group Breakdown
SELECT age_group, COUNT(*) AS visits, ROUND(AVG(wait_time_min), 1) AS avg_wait,
       ROUND(AVG(is_admitted) * 100, 1) AS admit_pct
FROM er_visits
GROUP BY age_group
ORDER BY age_group;

-- 4. Peak Arrival Hours
SELECT arrival_hour, COUNT(*) AS arrivals, ROUND(AVG(wait_time_min), 1) AS avg_wait
FROM er_visits
GROUP BY arrival_hour
ORDER BY arrivals DESC
LIMIT 8;

-- 5. Wait Time Band vs Satisfaction
SELECT CASE WHEN wait_time_min <= 20 THEN '0-20 min'
            WHEN wait_time_min <= 40 THEN '21-40 min'
            WHEN wait_time_min <= 60 THEN '41-60 min'
            ELSE '60+ min' END AS wait_band,
       COUNT(*) AS patients,
       ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM er_visits
GROUP BY wait_band
ORDER BY avg_satisfaction DESC;
