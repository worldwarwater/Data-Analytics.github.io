# Looker Studio Guide: Canada's 2030 Emissions Target

Build time: about 40 minutes. The result is a policy dashboard that tracks Canada against its target and lets viewers compare any peer country.

## 1. Connect the data

1. [lookerstudio.google.com](https://lookerstudio.google.com) → **Create → Report** → **File Upload** connector.
2. Upload as separate data sources:
   - `data/processed/ghg_by_country_year.csv` → `GHG Panel`
   - `data/processed/peer_comparison.csv` → `Peer Comparison`
   - `data/processed/canada_2030_pathways.csv` → `Canada Pathways`

## 2. Set field types (GHG Panel)

| Field | Type |
|---|---|
| `year` | Date → **Year (YYYY)**, so time-series charts work |
| `country` | Text (geo: Country, which enables a map) |
| `ghg_mt`, `co2`, `coal_co2`, `oil_co2`, `gas_co2`, `methane` | Number (1 decimal) |
| `ghg_per_capita_t` | Number (1 decimal) |
| `index_2005` | Number (0 decimals) |

## 3. Calculated fields (GHG Panel)

| Name | Formula | Notes |
|---|---|---|
| Change vs 2005 | `index_2005 / 100 - 1` | Type: Percent |
| Is Canada | `CASE WHEN country = "Canada" THEN "Canada" ELSE "Peers" END` | Used for highlight colours |

## 4. Build the page

**Controls**
- **Drop-down list** on `country` (multi-select, with Canada, United Kingdom, United States and Germany as the defaults).
- **Date range control** bound to `year`.

**Scorecards (filter each to country = Canada and the latest year with a chart-level filter)**
- `ghg_mt` → "2024 emissions (Mt)"
- `Change vs 2005` → "Change since 2005" (conditional colour: red if above -40%)
- `ghg_per_capita_t` → "Tonnes per person"
- A text box with "Required cut: 7–8.5% per year to 2030" (from the notebook).

**Charts**
1. **Time series**: `year` × `index_2005`, breakdown dimension `country`. Add a **reference line** at 60, labelled "Canada 2030 target (-40%)". This chart shows every country indexed to 2005 = 100, so big and small emitters are comparable.
2. **Bar chart** from `Peer Comparison`: `country` × `change_since_2005`, sorted ascending. Under Style, give Canada a different bar colour (e.g. orange).
3. **Stacked area chart**: `year` × `coal_co2`, `oil_co2`, `gas_co2`, with a filter of country = Canada. Title: "Canada CO₂ by fuel".
4. **Combo chart** from `Canada Pathways`: `year` × `trend_projection_mt` (line) and `target_path_40_mt` (line). Title: "Trend vs path to target".
5. **Geo chart (map)**: dimension `country`, metric `ghg_per_capita_t`, latest year.

## 5. Finishing touches

- Put a short "Bottom line" text box at the top: "Canada is 6% below 2005 and needs 40–45%. Population growth has offset a 23% per-person decline."
- Footer: "Source: Our World in Data (Global Carbon Project, Jones et al.). Excludes land use. Not Canada's official inventory."
- **Share → Anyone with the link can view**.
