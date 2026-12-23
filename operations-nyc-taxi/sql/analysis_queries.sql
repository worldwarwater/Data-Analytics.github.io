-- NYC Taxi Operations: SQL analysis queries (SQLite)
-- Table `trips` is the cleaned trip-level data exported by analysis.ipynb.

-- Q1: Demand and speed by time-of-day block
SELECT CASE WHEN hour BETWEEN 0 AND 5   THEN '1 Overnight (00-05)'
            WHEN hour BETWEEN 6 AND 9   THEN '2 Morning peak (06-09)'
            WHEN hour BETWEEN 10 AND 15 THEN '3 Midday (10-15)'
            WHEN hour BETWEEN 16 AND 19 THEN '4 Evening peak (16-19)'
            ELSE '5 Night (20-23)' END AS time_block,
       COUNT(*) AS trips,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM trips), 1) AS pct_of_trips,
       ROUND(AVG(speed_mph), 1) AS avg_speed_mph,
       ROUND(AVG(duration_min), 1) AS avg_duration_min
FROM trips
GROUP BY time_block
ORDER BY time_block;

-- Q2: Revenue per trip and per minute by pickup borough
SELECT pickup_borough,
       COUNT(*) AS trips,
       ROUND(AVG(total), 2) AS avg_total,
       ROUND(SUM(total - tip) / SUM(duration_min), 2) AS revenue_per_min_excl_tip
FROM trips
GROUP BY pickup_borough
ORDER BY trips DESC;

-- Q3: Tip rate on card trips by weekday vs weekend
SELECT CASE WHEN is_weekend THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       COUNT(*) AS card_trips,
       ROUND(100 * AVG(tip_pct), 1) AS avg_tip_pct,
       ROUND(100.0 * SUM(CASE WHEN tip = 0 THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_no_tip
FROM trips
WHERE payment = 'credit card'
GROUP BY day_type;

-- Q4: Top 5 routes (pickup zone to dropoff zone)
SELECT pickup_zone, dropoff_zone, COUNT(*) AS trips, ROUND(AVG(fare), 2) AS avg_fare
FROM trips
GROUP BY pickup_zone, dropoff_zone
ORDER BY trips DESC
LIMIT 5;
