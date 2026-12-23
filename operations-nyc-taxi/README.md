# NYC Taxi Operations: Demand, Congestion, Pricing and Tipping

**Role:** Operations Analyst · **Tools:** Python (pandas, SciPy, Matplotlib), SQL (SQLite), Looker Studio
**Data:** 6,433 yellow and green taxi trips from March 2019, a sample of the NYC Taxi & Limousine Commission trip records with zone names, via [seaborn-data](https://github.com/mwaskom/seaborn-data)

## Business question

A taxi fleet operator wants to schedule drivers and set expectations better:

1. When is demand highest?
2. When is traffic slowest, and how much does that cost in trip time?
3. What does a trip earn per mile and per minute?
4. What drives tipping, and how should reporting handle cash trips?

## Approach

1. **Cleaning:** derived duration and speed, then removed 147 records (2.3%) with missing zones or payment, zero distance, a duration under 1 minute or over 3 hours, or a fare below the flag drop.
2. **Feature engineering:** hour, weekday, distance band, fare per mile, earnings per minute, tip % (card trips only) and an airport flag.
3. **Analysis:** demand heatmap, speed by hour, unit economics by distance band, and tipping with Kruskal-Wallis and Mann-Whitney tests.
4. Wrote [4 SQL queries](sql/analysis_queries.sql) on the cleaned table.

## Key findings

- **Demand peaks from 17:00 to 22:00**, which carries 30% of trips. 18:00 is the busiest hour, and 01:00–05:59 carries only 6%.
- **Congestion halves speed.** Median speed falls from 17 mph at 05:00 to under 9 mph at 16:00. A 2-mile trip takes 15 minutes on a weekday daytime against 9 overnight.
- **Short trips are the most productive.** Under-1-mile trips earn about $1.66 a minute (excluding tips) against about $1.00 for 2–5 mile trips.
- **Tipping needs careful reporting.** Cash tips aren't recorded, so on card trips only, the median tip is **25.6% of the fare** and 73% of riders tip 20% or more. Weekend and weekday tipping are the same (p = 0.79).
- **Green-cab anomaly.** 46% of green-cab card trips record no tip, versus 5% for yellow cabs. This drives the apparent outer-borough gap, so terminal and tip-screen settings should be checked before blaming riders.

| | |
|---|---|
| ![Demand heatmap](charts/01_demand_heatmap.png) | ![Speed by hour](charts/02_speed_by_hour.png) |
| ![Fare by distance](charts/03_fare_by_distance.png) | ![Tip distribution](charts/04_tip_distribution.png) |

## Recommendations

1. Concentrate driver shifts between 16:00 and 22:00, and thin the overnight fleet outside weekends.
2. Use time-of-day ETAs in dispatch, and report earnings per hour alongside earnings per trip.
3. Audit green-cab payment terminals for tip capture.

## Files

```
operations-nyc-taxi/
├── analysis.ipynb
├── sql/analysis_queries.sql
├── data/raw/nyc_taxi_trips_mar2019.csv
├── data/processed/
│   ├── trips_clean.csv                 # Cleaned trip-level data with derived fields (Looker source)
│   ├── hourly_summary.csv              # Speed, duration and trips by hour
│   └── demand_by_weekday_hour.csv      # Heatmap table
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

**Limitations:** this is a sample of one month (March 2019), so it suits rates and patterns, not absolute volumes.
