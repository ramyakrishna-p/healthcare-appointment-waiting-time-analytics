-- SYNTHETIC outpatient waiting time EDA (table: appointments)
-- Long wait = over the 18-week referral-to-treatment standard, 126 days.

-- Overall waits and DNA rate
SELECT COUNT(*) AS appointments, AVG(wait_days) AS mean_wait_days,
       AVG(dna) AS dna_rate,
       AVG(CASE WHEN wait_days > 126 THEN 1.0 ELSE 0.0 END) AS pct_over_18_weeks
FROM appointments;

-- Waits and DNA by specialty
SELECT specialty, COUNT(*) AS appointments, AVG(wait_days) AS mean_wait_days,
       AVG(dna) AS dna_rate,
       AVG(CASE WHEN wait_days > 126 THEN 1.0 ELSE 0.0 END) AS pct_over_18_weeks
FROM appointments GROUP BY specialty ORDER BY mean_wait_days DESC;

-- Monthly trend in waits and DNA
SELECT month, AVG(wait_days) AS mean_wait_days, AVG(dna) AS dna_rate, COUNT(*) AS appointments
FROM appointments GROUP BY month ORDER BY month;

-- Waits by clinic
SELECT clinic, AVG(wait_days) AS mean_wait_days, AVG(dna) AS dna_rate, COUNT(*) AS appointments
FROM appointments GROUP BY clinic ORDER BY mean_wait_days DESC;

-- Routine vs urgent waits
SELECT referral_priority, AVG(wait_days) AS mean_wait_days, COUNT(*) AS appointments
FROM appointments GROUP BY referral_priority;
