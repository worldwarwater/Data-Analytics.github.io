-- 155 Years of the S&P 500: SQL analysis queries (SQLite)
-- Table `market_monthly` is exported by analysis.ipynb (one row per month since 1871).

-- Q1: Average CAPE and 10-year Treasury yield by decade
SELECT decade,
       ROUND(AVG(cape), 1)      AS avg_cape,
       ROUND(AVG(long_rate), 2) AS avg_10y_yield_pct,
       COUNT(*)                 AS months
FROM market_monthly
GROUP BY decade
ORDER BY decade;

-- Q2: The 10 months with the highest CAPE and what followed
SELECT date, ROUND(cape, 1) AS cape,
       ROUND(100 * fwd10_real_return, 1) AS next_10y_real_return_pct
FROM market_monthly
WHERE cape IS NOT NULL
ORDER BY cape DESC
LIMIT 10;

-- Q3: Deepest real drawdown reached in each decade
SELECT decade, ROUND(100 * MIN(drawdown), 1) AS worst_drawdown_pct
FROM market_monthly
WHERE drawdown IS NOT NULL
GROUP BY decade
ORDER BY worst_drawdown_pct
LIMIT 10;

-- Q4: Forward 10-year real return by starting CAPE band
SELECT CASE WHEN cape < 10 THEN 'a: under 10'
            WHEN cape < 15 THEN 'b: 10-15'
            WHEN cape < 20 THEN 'c: 15-20'
            WHEN cape < 25 THEN 'd: 20-25'
            WHEN cape < 30 THEN 'e: 25-30'
            ELSE 'f: 30+' END            AS cape_band,
       COUNT(*)                          AS months,
       ROUND(100 * AVG(fwd10_real_return), 1) AS avg_next_10y_real_return_pct,
       ROUND(100 * MIN(fwd10_real_return), 1) AS worst_pct
FROM market_monthly
WHERE fwd10_real_return IS NOT NULL
GROUP BY cape_band
ORDER BY cape_band;
