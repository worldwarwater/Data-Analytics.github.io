# Looker Studio Guide: NYC Taxi Operations Dashboard

Build time: about 45 minutes. The result is an operations dashboard that a dispatcher could filter by borough, cab colour and day type.

## 1. Connect the data

1. [lookerstudio.google.com](https://lookerstudio.google.com) → **Create → Report** → **File Upload** connector.
2. Upload `data/processed/trips_clean.csv` → name it `Taxi Trips`. This one trip-level file powers the whole dashboard.

## 2. Set field types

| Field | Type | Default aggregation |
|---|---|---|
| `pickup`, `dropoff` | Date & Time | n/a |
| `fare`, `tip`, `tolls`, `total` | Currency (USD) | Sum |
| `distance`, `duration_min`, `speed_mph` | Number | Average |
| `tip_pct` | Percent | Average |
| `fare_per_mile`, `revenue_per_min` | Currency | Average |
| `hour` | Number. Also create a text copy (see below) for bar charts. | n/a |
| `pickup_borough`, `dropoff_borough` | Text. Geo type: *none*. Boroughs aren't a Looker geo type. | n/a |
| `is_weekend`, `airport_trip` | Boolean | n/a |

## 3. Calculated fields

| Name | Formula | Type |
|---|---|---|
| Trips | `COUNT(pickup)` | Number |
| Hour Label | `CONCAT(IF(hour < 10, "0", ""), CAST(hour AS TEXT), ":00")` | Text |
| Card Tip Rate | `SUM(CASE WHEN payment = "credit card" THEN tip ELSE 0 END) / SUM(CASE WHEN payment = "credit card" THEN fare ELSE 0 END)` | Percent |
| No-Tip Share (card) | `SUM(CASE WHEN payment = "credit card" AND tip = 0 THEN 1 ELSE 0 END) / SUM(CASE WHEN payment = "credit card" THEN 1 ELSE 0 END)` | Percent |
| Earnings per Hour | `SUM(total - tip) / (SUM(duration_min) / 60)` | Currency |
| Time Block | `CASE WHEN hour < 6 THEN "1 Overnight" WHEN hour < 10 THEN "2 Morning peak" WHEN hour < 16 THEN "3 Midday" WHEN hour < 20 THEN "4 Evening peak" ELSE "5 Night" END` | Text |
| Day Type | `CASE WHEN is_weekend THEN "Weekend" ELSE "Weekday" END` | Text |

## 4. Build the page

**Controls (top row):** drop-down lists for `pickup_borough`, `color` and `Day Type`, plus a **date range control** on `pickup`.

**Scorecards:** `Trips`, `total` (Sum, "Revenue"), `speed_mph` (Average), `Card Tip Rate`, `Earnings per Hour`.

**Charts**
1. **Pivot table with heatmap** (the demand heatmap): row dimension `weekday`, column dimension `Hour Label`, metric `Trips`. Style → **Heatmap** on the metric. Sort weekdays Monday to Sunday by adding a helper field `CASE weekday WHEN "Monday" THEN 1 WHEN "Tuesday" THEN 2 WHEN "Wednesday" THEN 3 WHEN "Thursday" THEN 4 WHEN "Friday" THEN 5 WHEN "Saturday" THEN 6 ELSE 7 END` and sorting by it.
2. **Line chart**: `Hour Label` × `speed_mph` (Average). Title: "Average speed by hour". Speed, not trips, is what dispatch needs.
3. **Column chart**: `distance_band` × `fare_per_mile` and `revenue_per_min` (Average). Use two separate charts side by side rather than a dual axis.
4. **Bar chart**: `color` × `No-Tip Share (card)`, with breakdown by `pickup_borough`. This chart surfaces the green-cab anomaly.
5. **Table**: `pickup_zone`, `Trips`, `total`, `Card Tip Rate`, top 15 sorted by `Trips`.
6. **Donut chart**: `payment` × `Trips`, with a note that cash tips aren't recorded.

## 5. Finishing touches

- Title: "NYC Taxi Operations (March 2019 sample)". Footer: "Source: NYC TLC trip records (sample via seaborn-data). Tip rates use card trips only."
- Set the report theme's primary colour to one blue, and use orange only for the green-cab anomaly highlight.
- **Share → Anyone with the link can view**.
