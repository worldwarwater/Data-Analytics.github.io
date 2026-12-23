# Looker Studio Guide: S&P 500 Profitability Dashboard

Build time: about 45 minutes. The result is a one-page dashboard where a viewer picks a sector and sees its profitability, its DuPont profile and its company list.

## 1. Connect the data

1. Go to [lookerstudio.google.com](https://lookerstudio.google.com) → **Create → Report**.
2. Choose the **File Upload** connector and upload `data/processed/company_metrics.csv`. Name the data source `SP500 Company Metrics`.
   *Alternative:* import the CSV into Google Sheets (**File → Import**) and use the **Google Sheets** connector. This is easier to refresh later.
3. Add a second data source the same way for `data/processed/sector_summary.csv` (`SP500 Sector Summary`).

## 2. Set field types

In the data source editor (**Resource → Manage added data sources → Edit**):

| Field | Type |
|---|---|
| `revenue`, `operating_income`, `net_income`, `total_assets`, `equity`, `operating_cash_flow` | Currency (USD) |
| `net_margin`, `operating_margin`, `roe`, `roa` | Percent |
| `asset_turnover`, `equity_multiplier`, `cash_conversion` | Number (2 decimals) |
| `sector`, `sub_industry`, `company`, `Symbol` | Text |
| `fiscal_year_end` | Date |

Set **Default aggregation** for every ratio field to **Median** (Average would be skewed by outliers).

## 3. Create calculated fields

Click **Add a field** in the `SP500 Company Metrics` data source:

| Name | Formula | Type |
|---|---|---|
| Aggregate Net Margin | `SUM(net_income) / SUM(revenue)` | Percent |
| Revenue ($B) | `SUM(revenue) / 1e9` | Number |
| Net Income ($B) | `SUM(net_income) / 1e9` | Number |
| Earnings Quality Flag | `CASE WHEN sector != "Financials" AND net_income > 0 AND cash_conversion < 0.8 THEN "Review" ELSE "OK" END` | Text |
| Profit Status | `CASE WHEN net_income < 0 THEN "Loss-making" ELSE "Profitable" END` | Text |

## 4. Build the page

Use a 1200 × 900 canvas (**Theme and layout → Layout → Canvas size**).

**Row 1: Controls and KPI scorecards**
- **Drop-down list** control → dimension `sector` (lets the viewer filter the whole page).
- 4 **Scorecards**: `Record Count` (relabel "Companies"), `Revenue ($B)`, `Aggregate Net Margin`, `roe` (Median).

**Row 2: Sector comparison**
- **Bar chart** (horizontal): dimension `sector`, metric `net_margin` (Median), sorted descending. Title: "Median net margin by sector".
- **Bar chart** (horizontal): dimension `sector`, metric `roe` (Median). Title: "Median ROE by sector".

**Row 3: DuPont view**
- **Table** from `SP500 Sector Summary`: `sector`, `median_net_margin`, `median_asset_turnover`, `median_equity_multiplier`, `median_roe`. Turn on **heatmap** for each metric column (Style → Number columns → Heatmap).

**Row 4: Company drill-down**
- **Scatter chart**: dimension `company`, X = `asset_turnover`, Y = `net_margin`, bubble size = `revenue`. This shows margin vs efficiency at a glance.
- **Table**: `Symbol`, `company`, `sub_industry`, `Revenue ($B)`, `net_margin`, `roe`, `cash_conversion`, `Earnings Quality Flag`. Sort by `revenue` descending, 15 rows per page.
- **Pie or donut chart**: dimension `Profit Status`, metric `Record Count`.

## 5. Style tips

- Use one accent colour for bars (for example `#257de0`), and reserve orange for highlights such as the "Review" flag (conditional formatting on the table).
- Add a text box under the title: "Source: SEC 10-K filings (FY2025), S&P 500 constituents. Ratios are medians unless noted."
- **Share → Manage access → Anyone with the link can view**, then paste the link into this project's README and the portfolio site.
