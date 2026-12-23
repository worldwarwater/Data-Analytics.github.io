# Looker Studio Guide: 155 Years of the S&P 500

Build time: about 40 minutes. The result is a time-series dashboard with a date-range slider, valuation context and a bear-market table.

## 1. Connect the data

1. [lookerstudio.google.com](https://lookerstudio.google.com) → **Create → Report** → **File Upload** connector.
2. Upload these as separate data sources:
   - `data/processed/market_monthly.csv` → `Market Monthly`
   - `data/processed/worst_drawdowns.csv` → `Worst Drawdowns`
   - `data/processed/cape_quintiles.csv` → `CAPE Quintiles`
   - `data/processed/decade_returns.csv` → `Decade Returns`

## 2. Set field types (Market Monthly)

| Field | Type | Default aggregation |
|---|---|---|
| `date` | Date (YYYY-MM-DD) | n/a |
| `price`, `real_tr_index`, `real_price_index`, `cape`, `long_rate` | Number | Average |
| `drawdown`, `fwd10_real_return` | Percent | Average |
| `decade`, `year` | Number. Also duplicate `decade` as Text for charts. | n/a |

## 3. Calculated fields (Market Monthly)

| Name | Formula | Type |
|---|---|---|
| Earnings Yield | `1 / cape` | Percent |
| Valuation Zone | `CASE WHEN cape >= 30 THEN "Very expensive (30+)" WHEN cape >= 20 THEN "Expensive (20-30)" WHEN cape >= 12 THEN "Fair (12-20)" ELSE "Cheap (<12)" END` | Text |
| Bear Market | `CASE WHEN drawdown <= -0.2 THEN "In bear market (-20%+)" ELSE "Normal" END` | Text |

## 4. Build the page

**Controls (top row)**
- **Date range control** bound to `date`. Set the default to "Custom: 1950-01-01 to today" so the page loads on the modern era, and viewers can widen it.
- **Drop-down list** on `Valuation Zone`.

**Scorecards**
- `cape` (Aggregation: Max, with the date range set to the last month) → "Current CAPE"
- `fwd10_real_return` (Average) → "Avg next-10-year real return in selected period"
- `drawdown` (Min) → "Worst drawdown in selected period"

**Charts**
1. **Time series**: dimension `date`, metric `real_tr_index`. Style → Y-axis **Log scale** on. Title: "Growth of $1 after inflation".
2. **Time series**: `date` × `cape`, with a **reference line** at 16.6 (the long-run median since 1881). Title: "Shiller CAPE".
3. **Area chart**: `date` × `drawdown`. Title: "Drawdown from peak".
4. **Scatter chart**: dimension `date`, X = `cape`, Y = `fwd10_real_return`, with a **trendline** turned on (Style → Trendline → Polynomial or Linear). This is the key chart of the project.
5. **Bar chart** from `CAPE Quintiles`: `cape_bucket` × `median_fwd10`.
6. **Column chart** from `Decade Returns`: `decade` × `annualized_real_return`. Under Style, set the bar colour and turn on "Show data labels".
7. **Table** from `Worst Drawdowns`: `peak_date`, `trough_date`, `recovery_date`, `max_drawdown`, `months_to_recover`. Apply a heatmap on `max_drawdown`.

## 5. Finishing touches

- Add a text box with the 3 key talking points from the README.
- Add a footer: "Source: Robert Shiller, Yale (via datasets/s-and-p-500). Real = CPI-adjusted. Not investment advice."
- **Share → Anyone with the link can view**, then add the link to the README and the portfolio site.
