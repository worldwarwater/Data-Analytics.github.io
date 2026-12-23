-- Canada 2030 emissions target: SQL analysis queries (SQLite)
-- Table `ghg` is exported by analysis.ipynb: one row per country-year, 1990-2024,
-- ghg_mt = total GHG excluding land use (Mt CO2e).

-- Q1: Change in emissions since 2005 by country (latest year)
SELECT a.country,
       ROUND(b.ghg_mt, 0) AS ghg_2005_mt,
       ROUND(a.ghg_mt, 0) AS ghg_latest_mt,
       ROUND(100.0 * (a.ghg_mt / b.ghg_mt - 1), 1) AS pct_change_since_2005
FROM ghg a
JOIN ghg b ON a.country = b.country AND b.year = 2005
WHERE a.year = (SELECT MAX(year) FROM ghg) AND a.country <> 'World'
ORDER BY pct_change_since_2005;

-- Q2: Canada's peak emissions year and level
SELECT year, ROUND(ghg_mt, 0) AS ghg_mt
FROM ghg
WHERE country = 'Canada'
ORDER BY ghg_mt DESC
LIMIT 1;

-- Q3: Biggest single-year drops in Canada's emissions
SELECT year, ROUND(ghg_mt, 0) AS ghg_mt, ROUND(change_mt, 1) AS change_mt
FROM (SELECT year, ghg_mt, ghg_mt - LAG(ghg_mt) OVER (ORDER BY year) AS change_mt
      FROM ghg WHERE country = 'Canada')
WHERE change_mt IS NOT NULL
ORDER BY change_mt
LIMIT 5;

-- Q4: Emissions per person, latest year, ranked
SELECT country, ROUND(ghg_per_capita_t, 1) AS tonnes_per_person
FROM ghg
WHERE year = (SELECT MAX(year) FROM ghg)
ORDER BY tonnes_per_person DESC;
