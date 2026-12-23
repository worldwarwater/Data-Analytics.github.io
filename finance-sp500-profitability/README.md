# S&P 500 Profitability Benchmarking (FY2025)

**Role:** Financial Analyst · **Tools:** Python (pandas, SciPy, Matplotlib), SQL (SQLite), Looker Studio
**Data:** Latest 10-K figures for all S&P 500 companies (SEC EDGAR XBRL), via [datasets/s-and-p-500-companies-financials](https://github.com/datasets/s-and-p-500-companies-financials), joined to GICS sectors from [datasets/s-and-p-500-companies](https://github.com/datasets/s-and-p-500-companies)

## Business question

An investment committee wants a quick, defensible view of where profit is made in the S&P 500:

1. Which sectors earn the highest margins and returns on equity?
2. How concentrated is profit among the largest companies?
3. Are reported earnings backed by cash?
4. What drives each sector's ROE: margin, asset efficiency or leverage?

## Approach

1. **Cleaning:** joined GICS sectors and collapsed dual-class listings (GOOGL/GOOG, FOXA/FOX, NWSA/NWS) on the SEC CIK so profit isn't double-counted. Dropped companies with no revenue. ROE is computed only where equity is positive, because 30 companies have negative equity.
2. **SQL:** loaded the cleaned data into SQLite and wrote [4 queries](sql/analysis_queries.sql): a sector scorecard, top earners, negative-equity companies and an earnings-quality screen.
3. **Analysis:** sector medians, a Kruskal-Wallis test across sectors, a profit concentration curve, cash conversion (operating cash flow ÷ net income) and a DuPont decomposition.

## Key findings

- **Profitability differs sharply by sector** (Kruskal-Wallis H = 65.7, p < 0.001). Real Estate has the highest median net margin (21.5%), followed by Financials (18.9%) and Information Technology (16.9%). Consumer Staples is lowest (6.6%).
- **Margin is not the same as return.** Real Estate has the lowest median ROE (7.8%) because its assets turn over only 0.16 times a year. Consumer Discretionary leads ROE (31.8%) through fast asset turnover and leverage.
- **Aggregate and median views disagree.** Health Care's aggregate margin is 5.4% against a 13.1% median, because drug distributors with huge revenue and thin margins dominate the sector total.
- **Profit is concentrated.** The 10 most profitable companies earn about 39% of all S&P 500 net income, but only 17% of revenue.
- **Earnings quality is broadly strong.** The median non-financial company generates $1.54 of operating cash per $1 of profit. Only 13 of 392 convert less than 80%.

| | |
|---|---|
| ![Net margin by sector](charts/01_net_margin_by_sector.png) | ![Profit concentration](charts/04_profit_concentration.png) |
| ![DuPont drivers](charts/05_dupont_drivers.png) | ![Margin distribution](charts/03_net_margin_distribution.png) |

## Files

```
finance-sp500-profitability/
├── analysis.ipynb                # Full analysis with outputs
├── sql/analysis_queries.sql      # SQLite queries used in the notebook
├── data/raw/                     # Source snapshots (10-K financials, GICS sectors)
├── data/processed/
│   ├── company_metrics.csv       # One row per company with all ratios (Looker source)
│   └── sector_summary.csv        # Sector medians and totals (Looker source)
├── charts/                       # Exported charts
├── presentation.pptx              # Slide deck
└── LOOKER_STUDIO_GUIDE.md        # Step-by-step dashboard build
```

## How to run

```bash
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

## Slide deck

**[presentation.pptx](presentation.pptx)** is a 9-slide PowerPoint summary (executive summary, findings with native, editable charts, recommendations, methods). Speaker notes are included.

## Dashboard

See **[LOOKER_STUDIO_GUIDE.md](LOOKER_STUDIO_GUIDE.md)** for step-by-step instructions to build the interactive dashboard from `data/processed/`.

**Limitations:** this is a single fiscal year, so there is no trend, and fiscal year-ends differ across companies. Banks don't report operating income. XBRL tags vary by filer.
