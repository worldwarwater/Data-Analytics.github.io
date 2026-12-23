-- S&P 500 Profitability Benchmarking: SQL analysis queries (SQLite)
-- Table `companies` is the cleaned, joined dataset built in analysis.ipynb
-- (one row per company, ratios are decimals, e.g. 0.12 = 12%).

-- Q1: Sector scorecard: size, profitability and loss-makers
SELECT sector,
       COUNT(*)                                    AS companies,
       ROUND(SUM(revenue) / 1e9, 1)                AS revenue_bn,
       ROUND(SUM(net_income) / 1e9, 1)             AS net_income_bn,
       ROUND(100.0 * SUM(net_income) / SUM(revenue), 1) AS aggregate_net_margin_pct,
       SUM(CASE WHEN net_income < 0 THEN 1 ELSE 0 END)  AS loss_making
FROM companies
GROUP BY sector
ORDER BY aggregate_net_margin_pct DESC;

-- Q2: Top 10 companies by net income and their share of the index total
SELECT Symbol, company, sector,
       ROUND(net_income / 1e9, 1) AS net_income_bn,
       ROUND(100.0 * net_income / (SELECT SUM(net_income) FROM companies), 1) AS share_of_index_profit_pct
FROM companies
ORDER BY net_income DESC
LIMIT 10;

-- Q3: Companies with negative shareholders' equity (ROE not meaningful)
SELECT Symbol, company, sector,
       ROUND(equity / 1e9, 1)      AS equity_bn,
       ROUND(net_income / 1e9, 1)  AS net_income_bn
FROM companies
WHERE equity <= 0
ORDER BY equity;

-- Q4: Earnings quality: profitable non-financial companies converting < 80% of profit to operating cash
--     (bank operating cash flow reflects loan/trading flows, so Financials are excluded)
SELECT sector,
       COUNT(*) AS profitable_companies,
       SUM(CASE WHEN operating_cash_flow < 0.8 * net_income THEN 1 ELSE 0 END) AS low_cash_conversion,
       ROUND(100.0 * SUM(CASE WHEN operating_cash_flow < 0.8 * net_income THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_low
FROM companies
WHERE net_income > 0 AND sector <> 'Financials'
GROUP BY sector
ORDER BY pct_low DESC;
