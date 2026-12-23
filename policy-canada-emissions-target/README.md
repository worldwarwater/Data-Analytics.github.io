# Is Canada on Track for its 2030 Emissions Target?

**Role:** Policy Analyst · **Tools:** Python (pandas, NumPy, Matplotlib), SQL (SQLite), Looker Studio
**Data:** [Our World in Data CO₂ and GHG emissions dataset](https://github.com/owid/co2-data) (Global Carbon Project, Jones et al., Maddison GDP), G7 + Australia, 1990–2024

## Policy question

Canada committed to cut greenhouse-gas emissions **40–45% below 2005 levels by 2030**. A briefing for a policy team needs to answer:

1. How far has Canada come, and how fast must it cut from here?
2. How does Canada compare with G7 peers and Australia?
3. What explains the trend: fuel mix, population growth, emissions per person or per dollar of GDP?

> **Caveat:** OWID estimates use a different methodology from Canada's official National Inventory Report. The target is applied to this dataset's own 2005 baseline, so comparisons are internally consistent. Absolute megatonne figures should not be quoted as official statistics.

## Approach

1. Used total GHG **excluding land use** (Mt CO₂e), which is less volatile and comparable across countries.
2. Calculated progress against the target, the required annual reduction rate and a 10-year trend projection to 2030.
3. Compared peers on change since 2005, emissions per person and emissions per dollar of GDP.
4. Decomposed Canada's change into population growth and per-person emissions, and analyzed the fuel mix (coal, oil, gas).
5. Wrote [4 SQL queries](sql/analysis_queries.sql), including a window-function query for the largest year-over-year drops.

## Key findings

- **Off track.** Canada's 2024 emissions were only **6.3% below 2005**, against a 40–45% target.
- **Required pace:** a cut of **7–8.5% every year to 2030**, against an average of -0.3% a year since 2005. On the current 10-year trend, emissions land about 200 Mt above the 40% target.
- **Peers show it's possible.** The UK (-46%) and Italy (-40%) have already cut 40% or more. Canada's 15.9 t per person is about three times the UK's or France's.
- **Population growth is the hidden headwind.** Emissions per person fell 23.5%, but the population grew 22.5%, the fastest in the G7.
- **Fuel switching worked once.** Coal CO₂ fell 75% (coal-power phase-outs), but natural gas CO₂ rose 47% and is now the largest source of growth.

| | |
|---|---|
| ![Canada vs target](charts/01_canada_vs_target.png) | ![Fuel mix](charts/03_canada_fuel_mix.png) |

![Peer comparison](charts/02_peer_comparison.png)

## Policy options (for further analysis)

1. Methane and flaring regulation in oil and gas, which is fast, low-cost abatement.
2. Track intensity KPIs (t per person, kg per $ of GDP) alongside the absolute target.
3. Electrify buildings and transport now that most provincial grids are coal-free.

## Files

```
policy-canada-emissions-target/
├── analysis.ipynb
├── sql/analysis_queries.sql
├── data/raw/owid_ghg_g7_australia_1990_2025.csv
├── data/processed/
│   ├── ghg_by_country_year.csv     # Country-year panel incl. index (2005 = 100) (Looker source)
│   ├── peer_comparison.csv         # One row per country
│   └── canada_2030_pathways.csv    # Trend vs target paths, 2024-2030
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
