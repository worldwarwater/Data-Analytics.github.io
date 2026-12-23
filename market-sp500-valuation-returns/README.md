# 155 Years of the S&P 500: Valuations, Drawdowns and Long-Run Returns

**Role:** Market Analyst · **Tools:** Python (pandas, NumPy, SciPy, Matplotlib), SQL (SQLite), Looker Studio
**Data:** Robert Shiller's monthly S&P Composite data (price, dividends, earnings, CPI, 10-year yield, CAPE), 1871–2026, via [datasets/s-and-p-500](https://github.com/datasets/s-and-p-500)

## Business question

A wealth-management team wants evidence-based talking points for clients asking "is now a good time to invest?"

1. What has the market returned after inflation, and how much came from dividends?
2. How deep and how long were the worst bear markets?
3. Does today's valuation (Shiller CAPE) say anything about the next 10 years?
4. How often has a 10- or 20-year holding period lost money after inflation?

## Approach

1. Built a **real total-return index** (dividends reinvested monthly, deflated by CPI).
2. Measured **returns by decade**, **drawdown episodes** (peak, trough, recovery) and **rolling 10- and 20-year returns**.
3. Paired every month's starting CAPE with the **next 10 years' real return** (1,629 starting points). Analyzed with Spearman correlation, a log-linear fit and CAPE quintiles.
4. Wrote [4 SQL queries](sql/analysis_queries.sql) on the monthly table: CAPE by decade, the most expensive months, the worst drawdowns and returns by CAPE band.

## Key findings

- **About 7.1% a year after inflation since 1871**, with dividends reinvested. Price alone returned 2.7%, so **dividends supplied about 62% of the real return**.
- **Bear markets are deep and slow to heal.** 1929 fell 77% in real terms. The 2000–2009 period fell 52% and took about 12.75 years (153 months) to recover.
- **Valuation matters.** Starting CAPE explains about 26% of the variation in the next decade's real return (Spearman ρ = -0.45). The cheapest fifth of months (CAPE below 11) never had a negative real decade. In the most expensive fifth (CAPE above 21), the median was 4.5% a year and 27% of decades lost money.
- **Today is expensive.** The December 2026 CAPE of 38.3 is above 98% of history. The only fully observed precedent (1997–2000) was followed by negative 10-year real returns. That is a single episode, so it is a caution, not a forecast.
- **Time helps.** 11% of 10-year periods lost money after inflation, but only one 20-year window did (ending 1921, -0.2% a year).

| | |
|---|---|
| ![Growth of $1](charts/01_growth_of_1_dollar.png) | ![CAPE vs forward returns](charts/04_cape_vs_forward_returns.png) |
| ![Drawdowns](charts/03_drawdowns.png) | ![Returns by decade](charts/02_returns_by_decade.png) |

## Files

```
market-sp500-valuation-returns/
├── analysis.ipynb                 # Full analysis with outputs
├── sql/analysis_queries.sql       # SQLite queries used in the notebook
├── data/raw/shiller_sp500_monthly.csv
├── data/processed/
│   ├── market_monthly.csv         # Monthly series: price, CAPE, real TR index, drawdown, forward return (Looker source)
│   ├── worst_drawdowns.csv        # 8 worst bear markets
│   ├── cape_quintiles.csv         # Forward returns by starting CAPE quintile
│   └── decade_returns.csv         # Real return by decade
├── charts/
├── presentation.pptx              # Slide deck
└── LOOKER_STUDIO_GUIDE.md
```

## How to run

```bash
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

## Slide deck

**[presentation.pptx](presentation.pptx)** is a 9-slide PowerPoint summary (executive summary, findings with native, editable charts, recommendations, methods). Speaker notes are included.

## Dashboard

See **[LOOKER_STUDIO_GUIDE.md](LOOKER_STUDIO_GUIDE.md)**.

**Limitations:** the data uses monthly average prices and ignores fees and taxes. The index composition has changed a lot since 1871. Overlapping 10-year windows overstate statistical confidence. This is analysis for education, not investment advice.
