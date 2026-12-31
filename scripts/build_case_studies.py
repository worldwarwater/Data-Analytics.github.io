"""Generates the case-study pages in case-studies/ from the content below.

Usage: python scripts/build_case_studies.py
Interactive chart markup lives in scripts/case_study_viz.json (one block per project);
the charts themselves are drawn by assets/app.js from assets/data.js.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = "https://github.com/worldwarwater/Data-Analytics.github.io"
VIZ = json.load(open(os.path.join(ROOT, "scripts", "case_study_viz.json")))

CASES = [
    {
        "slug": "sp500-profitability", "folder": "finance-sp500-profitability", "viz": "finance",
        "role": "Financial Analyst", "title": "Where the S&P 500 makes its money",
        "tools": ["Python", "pandas", "SciPy", "SQL (SQLite)", "Looker Studio"],
        "tldr": [("21.5%", "Median net margin in Real Estate, the highest sector"),
                 ("38.8%", "Share of S&P 500 profit earned by just 10 companies"),
                 ("$1.54", "Operating cash per $1 of profit (median, non-financials)")],
        "summary": "Benchmarked the latest 10-K results of 493 S&P 500 companies across 11 sectors to show an investment committee where profit is made, how concentrated it is, and what drives each sector's return on equity.",
        "problem": "An investment committee wanted a quick, defensible view of S&P 500 profitability. Which sectors earn the best margins and returns, how much of the profit sits in a few mega-caps, and whether earnings are backed by cash.",
        "data": ("Latest annual 10-K figures for 503 companies from SEC EDGAR XBRL filings, joined to GICS sectors.", "https://github.com/datasets/s-and-p-500-companies-financials"),
        "approach": [("Clean", "Joined GICS sectors, collapsed dual-class listings (GOOGL/GOOG) on the SEC CIK, and flagged 30 negative-equity companies"),
                     ("Query", "Four SQL queries: a sector scorecard, top earners, negative equity and an earnings-quality screen"),
                     ("Analyze", "Sector medians, a Kruskal-Wallis test, a profit-concentration curve and DuPont decomposition"),
                     ("Communicate", "Notebook, Looker Studio dashboard guide and a 9-slide deck")],
        "findings": ["<strong>Profitability differs sharply by sector</strong> (Kruskal-Wallis H = 65.7, p &lt; 0.001). Real Estate leads on median net margin (21.5%), and Consumer Staples is lowest (6.6%).",
                     "<strong>Margin isn't return.</strong> Real Estate has the lowest median ROE (7.8%) because its assets turn over very slowly (the lowest turnover of any sector). Consumer Discretionary leads ROE (31.8%) through turnover and leverage.",
                     "<strong>Profit is concentrated.</strong> The 10 most profitable companies earn 38.8% of all net income but book only 17% of revenue.",
                     "<strong>Earnings are cash-backed.</strong> Only 13 of 392 non-financial companies convert less than 80% of profit into operating cash."],
        "recs": ["Report sector medians alongside totals. Health Care's aggregate margin (5.4%) hides a 13.1% median.",
                 "Track a separate mega-cap view, since about 39% of profit sits in 10 names.",
                 "Judge each sector on its own ROE driver: leverage for Financials, turnover for consumer sectors, margin for Tech."],
        "gallery": ["charts/05_dupont_drivers.png", "charts/04_profit_concentration.png"],
        "links": [("Notebook", f"{GH}/blob/main/finance-sp500-profitability/analysis.ipynb"), ("SQL queries", f"{GH}/blob/main/finance-sp500-profitability/sql/analysis_queries.sql"),
                  ("Slide deck (PPTX)", "../finance-sp500-profitability/presentation.pptx"), ("Looker Studio guide", f"{GH}/blob/main/finance-sp500-profitability/LOOKER_STUDIO_GUIDE.md")],
        "limits": "This is a single fiscal year, so there is no trend, and fiscal year-ends differ across companies. Banks don't report operating income.",
    },
    {
        "slug": "sp500-valuation-returns", "folder": "market-sp500-valuation-returns", "viz": "market",
        "role": "Market Analyst", "title": "155 years of the S&P 500: what valuations tell us",
        "tools": ["Python", "NumPy", "SciPy", "SQL (SQLite)", "Looker Studio"],
        "tldr": [("7.1%", "Real return per year since 1871, dividends reinvested"), ("62%", "Share of that return that came from dividends"), ("38.3", "CAPE in December 2026, above 98% of history")],
        "summary": "Rebuilt an inflation-adjusted total-return index for the S&P 500 back to 1871, measured every major bear market, and tested whether starting valuation predicts the next decade's return.",
        "problem": "A wealth-management team needed evidence-based talking points for clients asking whether now is a good time to invest: long-run returns, how bad bear markets get, and what today's valuation implies.",
        "data": ("Robert Shiller's monthly S&P Composite data (price, dividends, earnings, CPI, 10-year yield, CAPE), 1871–2026.", "https://github.com/datasets/s-and-p-500"),
        "approach": [("Build", "A real total-return index with dividends reinvested monthly and deflated by CPI"),
                     ("Measure", "Returns by decade, drawdown episodes (peak, trough, recovery) and rolling 10- and 20-year returns"),
                     ("Test", "Paired 1,629 starting months with the next 10 years' return, using Spearman correlation, a log-linear fit and CAPE quintiles"),
                     ("Communicate", "Notebook, SQL checks, Looker Studio guide and a 9-slide deck")],
        "findings": ["<strong>About 7.1% a year after inflation</strong> since 1871. Price alone gave 2.7%, so dividends supplied about 62% of the real return.",
                     "<strong>Bear markets are deep and slow.</strong> 1929 fell 77% in real terms, and 2000–2009 needed almost 13 years to recover.",
                     "<strong>Valuation matters.</strong> Starting from the cheapest fifth, the median decade returned 10.6% a year. From the most expensive fifth, the median was 4.5% a year and 27% of decades lost money.",
                     "<strong>Time helps.</strong> 11% of 10-year periods lost money after inflation, but only one 20-year window did."],
        "recs": ["Set client expectations below the long-run 7% while CAPE is near 38.", "Emphasize dividends and reinvestment over market timing.", "Frame equities as a 20-year asset, where the historical loss rate is close to zero."],
        "gallery": ["charts/01_growth_of_1_dollar.png", "charts/03_drawdowns.png"],
        "links": [("Notebook", f"{GH}/blob/main/market-sp500-valuation-returns/analysis.ipynb"), ("SQL queries", f"{GH}/blob/main/market-sp500-valuation-returns/sql/analysis_queries.sql"),
                  ("Slide deck (PPTX)", "../market-sp500-valuation-returns/presentation.pptx"), ("Looker Studio guide", f"{GH}/blob/main/market-sp500-valuation-returns/LOOKER_STUDIO_GUIDE.md")],
        "limits": "The data uses monthly average prices and ignores fees and taxes. Overlapping 10-year windows overstate statistical confidence. Educational analysis, not investment advice.",
    },
    {
        "slug": "canada-emissions-target", "folder": "policy-canada-emissions-target", "viz": "policy",
        "role": "Policy Analyst", "title": "Is Canada on track for its 2030 emissions target?",
        "tools": ["Python", "pandas", "SQL (window functions)", "Looker Studio"],
        "tldr": [("-6.3%", "Change in emissions 2005–2024 (target: -40% to -45%)"), ("7–8.5%", "Cut needed every year to 2030"), ("+22.5%", "Population growth since 2005, while per-person emissions fell 23.5%")],
        "summary": "Measured Canada's greenhouse-gas emissions against its 2030 commitment and G7 peers, then broke the trend down into population, emissions per person and fuel mix to show where policy effort should go.",
        "problem": "Canada committed to cut emissions 40–45% below 2005 by 2030. A policy team needed to know how far off track it is, how peers compare, and which drivers explain the gap.",
        "data": ("Our World in Data CO₂ and greenhouse-gas dataset (Global Carbon Project, Jones et al.) for the G7 and Australia, 1990–2024. These estimates differ from Canada's official inventory, so the target is applied to the dataset's own 2005 baseline.", "https://github.com/owid/co2-data"),
        "approach": [("Define", "Total GHG excluding land use: comparable across countries and less volatile"),
                     ("Measure", "Progress vs target, the required annual cut, and a 10-year trend projection to 2030"),
                     ("Compare", "Peers on change since 2005, emissions per person and per dollar of GDP"),
                     ("Decompose", "Population × per-person emissions, plus coal / oil / gas fuel mix")],
        "findings": ["<strong>Off track.</strong> 2024 emissions were only 6.3% below 2005. The current trend lands about 200 Mt above the 40% target.",
                     "<strong>Peers show it's possible.</strong> The UK (-46%) and Italy (-40%) have already reached Canada's goal.",
                     "<strong>Population is the hidden headwind.</strong> Emissions per person fell 23.5%, but population grew 22.5%.",
                     "<strong>Fuel switching worked once.</strong> Coal CO₂ fell 75%, but natural gas CO₂ rose 47% over the same period."],
        "recs": ["Target natural gas, the one fuel whose emissions grew, starting with oil and gas methane and flaring.", "Track intensity KPIs (t per person, kg per $ of GDP) alongside the absolute target.", "Electrify heat and transport as the grid gets cleaner, to cut the oil and gas used directly."],
        "gallery": ["charts/02_peer_comparison.png", "charts/03_canada_fuel_mix.png"],
        "links": [("Notebook", f"{GH}/blob/main/policy-canada-emissions-target/analysis.ipynb"), ("SQL queries", f"{GH}/blob/main/policy-canada-emissions-target/sql/analysis_queries.sql"),
                  ("Slide deck (PPTX)", "../policy-canada-emissions-target/presentation.pptx"), ("Looker Studio guide", f"{GH}/blob/main/policy-canada-emissions-target/LOOKER_STUDIO_GUIDE.md")],
        "limits": "OWID totals differ from the official National Inventory Report. Land use is excluded. GDP data ends in 2022. The projection is linear, not an energy-system model.",
    },
    {
        "slug": "nyc-taxi-operations", "folder": "operations-nyc-taxi", "viz": "operations",
        "role": "Operations Analyst", "title": "NYC taxi operations: when to drive, what pays, who tips",
        "tools": ["Python", "pandas", "SciPy", "SQL (SQLite)", "Looker Studio"],
        "tldr": [("30%", "Share of trips between 17:00 and 22:00"), ("17 → 9", "Median mph from 05:00 to 16:00"), ("46%", "Green-cab card trips recording a $0 tip (yellow: 5%)")],
        "summary": "Cleaned 6,286 NYC taxi trips and turned them into a fleet-scheduling view: when demand peaks, how congestion cuts productivity, what each trip length earns per minute, and a tipping anomaly worth auditing.",
        "problem": "A taxi fleet operator wanted to schedule drivers better and understand productivity. When to put cars on the road, how much traffic costs, and what drives tips.",
        "data": ("6,433 yellow and green taxi trips from March 2019, a sample of NYC Taxi & Limousine Commission trip records with zone names.", "https://github.com/mwaskom/seaborn-data"),
        "approach": [("Clean", "Derived duration and speed, and removed 147 bad records (zero distance, impossible times, missing zones)"),
                     ("Engineer", "Hour, weekday, distance band, fare per mile, earnings per minute and card-only tip %"),
                     ("Analyze", "Demand heatmap, speed curve, unit economics, and Kruskal-Wallis and Mann-Whitney tests"),
                     ("Communicate", "Notebook, SQL, Looker Studio guide and a 9-slide deck")],
        "findings": ["<strong>Demand peaks in the evening.</strong> 17:00–22:00 carries 30% of trips, and 18:00 is the busiest hour.",
                     "<strong>Congestion halves speed.</strong> 17 mph at 05:00 against under 9 mph at 16:00. A 2-mile trip takes 15 minutes on weekday daytime, against 9 overnight.",
                     "<strong>Short trips are the most productive.</strong> Under a mile earns about $1.66 a minute, against about $1.00 for 2–5 miles.",
                     "<strong>Tips need careful reporting.</strong> Cash tips aren't recorded. Card riders tip a median of 25.6%, but 46% of green-cab card trips show $0."],
        "recs": ["Concentrate shifts between 16:00 and 22:00, and thin the overnight fleet outside weekends.", "Use time-of-day ETAs and report earnings per hour, not just per trip.", "Audit green-cab payment terminals before concluding that riders tip less."],
        "gallery": ["charts/01_demand_heatmap.png", "charts/03_fare_by_distance.png"],
        "links": [("Notebook", f"{GH}/blob/main/operations-nyc-taxi/analysis.ipynb"), ("SQL queries", f"{GH}/blob/main/operations-nyc-taxi/sql/analysis_queries.sql"),
                  ("Slide deck (PPTX)", "../operations-nyc-taxi/presentation.pptx"), ("Looker Studio guide", f"{GH}/blob/main/operations-nyc-taxi/LOOKER_STUDIO_GUIDE.md")],
        "limits": "This is an approximately 6,400-trip sample of one month (March 2019), so it supports rates and patterns, not fleet sizing.",
    },
    {
        "slug": "marketing-segmentation-roi", "folder": "marketing-campaign-analysis", "viz": "marketing",
        "role": "Marketing Analyst", "title": "Marketing campaign segmentation & ROI",
        "tools": ["Python", "SQL", "Scikit-learn", "SciPy", "Looker Studio"],
        "tldr": [("2,205", "Customers segmented with RFM and K-Means"), ("48%", "Campaign response from Champions, against 11% for Hibernating"), ("9", "Statistical tests validating the segments")],
        "summary": "Segmented retail customers with RFM scoring and K-Means clustering, compared campaign response across segments and channels, and validated the differences statistically.",
        "problem": "A retailer wanted to know which customers are worth targeting, how they respond to campaigns, and which channels deliver the best return.",
        "data": ("Kaggle marketing campaign dataset: 2,240 customers (2,205 after cleaning) with demographics, spend by category, channel purchases and campaign responses.", "https://www.kaggle.com/datasets/jackdaoud/marketing-data"),
        "approach": [("Clean", "Handled missing income and outliers, and engineered age, tenure and total spend"),
                     ("Segment", "RFM scoring into 8 segments, plus K-Means clustering (K = 4)"),
                     ("Test", "9 tests including chi-square, ANOVA, t-test and Mann-Whitney"),
                     ("Communicate", "Notebooks, SQL queries and a live Looker Studio dashboard")],
        "findings": ["<strong>Hibernating customers are 68% of the base and 61% of spend.</strong> Loyal customers are 10% of the base but 21% of spend.",
                     "<strong>Champions respond at 48%</strong>, against 11% for Hibernating customers.",
                     "<strong>Income explains about 68% of the variance in spend</strong> (Pearson r = 0.82).",
                     "Channel ROI uses assumed contact costs, because the dataset has no cost data."],
        "recs": ["Focus campaign budget on Champions, Loyal and Promising segments, which have the highest response rates.", "Build a reactivation offer for the large Hibernating base rather than broad campaigns.", "Collect real contact-cost data to replace the ROI assumptions."],
        "gallery": ["visualizations/03_roi_by_channel.png", "visualizations/01_rfm_segment_distribution.png"],
        "links": [("Notebooks", f"{GH}/tree/main/marketing-campaign-analysis/notebooks"), ("Project README", "../marketing-campaign-analysis/"), ("Live dashboard ↗", "https://lookerstudio.google.com/s/sN0LOkumv0o")],
        "limits": "Channel ROI relies on assumed contact costs. The data is a single retailer snapshot.",
    },
    {
        "slug": "customer-churn", "folder": "customer-churn-analysis", "viz": "churn",
        "role": "Marketing Analyst", "title": "Customer churn analysis & prediction",
        "tools": ["Python", "pandas", "Scikit-learn", "Looker Studio"],
        "tldr": [("26.5%", "Overall churn rate across 7,043 customers"), ("43%", "Churn on month-to-month contracts (two-year: 3%)"), ("0.84", "ROC-AUC of the logistic regression risk model")],
        "summary": "Explored churn across 7,043 telecom customers, identified the drivers that matter, and built a logistic regression model that scores each customer's risk of leaving.",
        "problem": "A telecom company was losing customers and wanted to know why, and which customers were most likely to leave next, so retention teams could act early.",
        "data": ("IBM Telco Customer Churn dataset: 7,043 customers and 21 columns (contract, tenure, services, billing, churn).", "https://github.com/IBM/telco-customer-churn-on-icp4d"),
        "approach": [("Clean", "Fixed types and missing charges, and engineered tenure bands and service counts"),
                     ("Explore", "Churn by contract, tenure, internet type, payment method and add-on services"),
                     ("Model", "Logistic regression with a train/test split, ROC-AUC of about 0.84, and risk tiers"),
                     ("Communicate", "Notebook and a live Looker Studio dashboard")],
        "findings": ["<strong>Contract type shows the widest gap.</strong> Month-to-month customers churn at 43%, against 11% (one-year) and 3% (two-year).",
                     "<strong>The first year carries the most risk</strong>, at 47% churn. It falls to 29% in year 2 and 10% after year 4.",
                     "Churned customers pay more ($74 vs $61 a month), and fiber customers churn at 42% against 19% for DSL.",
                     "Electronic check payers churn at 45%, against 15–19% for other payment methods."],
        "recs": ["Offer incentives to move month-to-month customers onto annual contracts (see the calculator above).", "Build an onboarding and early-retention program for the first 12 months.", "Survey departing fiber customers to find out why they leave before changing prices."],
        "gallery": ["charts/03_churn_by_tenure.png", "charts/05_churn_by_internet.png"],
        "links": [("Notebook", f"{GH}/blob/main/customer-churn-analysis/churn_analysis.ipynb"), ("Project README", "../customer-churn-analysis/"), ("Live dashboard ↗", "https://lookerstudio.google.com/s/ra8vaWVRUzQ")],
        "limits": "Observational data, so the drivers are associations, not proven causes. The model is a baseline logistic regression that catches 54% of churners at the default cutoff.",
    },
    {
        "slug": "job-market-pipeline", "folder": "job-market-analysis", "viz": "jobs",
        "role": "Business Analyst", "title": "Job market analysis pipeline",
        "tools": ["Python", "SQL", "SQLite", "SciPy", "Looker Studio"],
        "tldr": [("2,500", "Data-role job postings in the pipeline"), ("10", "SQL business questions answered"), ("+59%", "More applicants on remote roles")],
        "summary": "An end-to-end pipeline: generated 2,500 data-role job postings, modelled them in a normalized SQLite database, answered 10 business questions in SQL and tested the results statistically.",
        "problem": "Job seekers want to know which data skills pay the most, whether remote work pays differently, and what entry-level analysts should learn first.",
        "data": ("A synthetic dataset built with generate_dataset.py. The project demonstrates the pipeline and SQL, not real market figures.", "../job-market-analysis/"),
        "approach": [("Generate", "Realistic synthetic postings with salary, skills, location and experience"),
                     ("Model", "A normalized SQLite schema: postings, skills and categories"),
                     ("Query", "10 SQL analysis queries: skill pay, remote gap, city rankings, skill pairs"),
                     ("Test", "T-tests, ANOVA, chi-square and Cohen's d, with a Looker Studio dashboard")],
        "findings": ["ML tools (TensorFlow, Spark MLlib, Scikit-learn) carry a <strong>$20–25K premium</strong> over core skills.",
                     "Remote roles pay about <strong>$4,400 more</strong> but draw <strong>59% more applicants</strong>.",
                     "Average pay more than doubles from entry level ($80K) to lead ($171K)."],
        "recs": ["Pair SQL and Python with one BI tool for the broadest entry-level coverage.", "Treat ML skills as the main salary lever after the core stack.", "Expect much stronger competition for remote roles."],
        "gallery": ["charts/05_salary_by_experience.png", "charts/02_salary_by_work_type.png"],
        "links": [("SQL queries", f"{GH}/blob/main/job-market-analysis/sql/analysis_queries.sql"), ("Project README", "../job-market-analysis/"), ("Live dashboard ↗", "https://lookerstudio.google.com/s/g3VbO0T8B4c")],
        "limits": "The dataset is synthetic, so the findings illustrate the method rather than the real job market.",
    },
]

E = html.escape


def page(c, prev_c, next_c):
    tl = "".join(f'<div class="kpi"><b>{E(v)}</b><span>{E(l)}</span></div>' for v, l in c["tldr"])
    tools = "".join(f"<li>{E(t)}</li>" for t in c["tools"])
    steps = "".join(f'<li><span class="step-n">{i+1}</span><div><h4>{E(h)}</h4><p>{E(t)}</p></div></li>' for i, (h, t) in enumerate(c["approach"]))
    finds = "".join(f"<li>{f}</li>" for f in c["findings"])
    recs = "".join(f"<li>{E(r)}</li>" for r in c["recs"])
    gal = "".join(f'<figure><img src="../{c["folder"]}/{g}" alt="{E(os.path.splitext(os.path.basename(g))[0][3:].replace("_", " "))} chart" loading="lazy"></figure>' for g in c["gallery"])
    links = "".join(f'<a class="btn{" primary" if i == 0 else ""}" href="{E(u)}">{E(t)}</a>' for i, (t, u) in enumerate(c["links"]))
    viz = VIZ[c["viz"]]
    calc = viz.get("calc", "")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(c["title"])} | Stephen Drani</title>
<meta name="description" content="{E(c["summary"])}">
<link rel="stylesheet" href="../assets/style.css">
<script>(function () {{ var t = localStorage.getItem('theme'); if (t) document.documentElement.setAttribute('data-theme', t); }})();</script>
</head>
<body class="case">
<header class="nav">
  <div class="wrap nav-inner">
    <a class="brand" href="../"><span class="mono">SD</span> Stephen Drani</a>
    <nav>
      <a href="../#work">Work</a>
      <a href="../#skills">Skills</a>
      <a href="../#about">About</a>
      <a href="../#contact">Contact</a>
      <button id="theme-toggle" class="icon-btn" aria-label="Toggle dark mode" title="Toggle dark mode"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
    </nav>
  </div>
</header>
<main>
  <section class="wrap case-hero">
    <a class="back" href="../#work">← All case studies</a>
    <p class="role-tag">{E(c["role"])}</p>
    <h1>{E(c["title"])}</h1>
    <p class="lede">{E(c["summary"])}</p>
    <ul class="tool-chips">{tools}</ul>
    <div class="kpis">{tl}</div>
  </section>

  <section class="wrap case-grid">
    <div class="case-main">
      <h2>The problem</h2>
      <p>{E(c["problem"])}</p>
      <h2>The data</h2>
      <p>{E(c["data"][0])} <a href="{E(c["data"][1])}">Source ↗</a></p>
      <h2>Approach</h2>
      <ol class="steps">{steps}</ol>
    </div>
    <aside class="case-side">
      <h3>Deliverables</h3>
      <div class="side-links">{links}</div>
      <h3>Limitations</h3>
      <p class="note">{E(c["limits"])}</p>
    </aside>
  </section>

  <section class="wrap">
    <h2>Explore the data</h2>
    <div class="panel">{viz["viz"]}</div>
  </section>

  <section class="wrap case-grid">
    <div class="case-main">
      <h2>Key findings</h2>
      <ul class="findings">{finds}</ul>
      {calc}
    </div>
    <aside class="case-side recs">
      <h3>Recommendations</h3>
      <ol>{recs}</ol>
    </aside>
  </section>

  <section class="wrap">
    <h2>From the analysis</h2>
    <div class="gallery">{gal}</div>
  </section>

  <nav class="wrap pager" aria-label="More case studies">
    <a href="{prev_c["slug"]}.html"><span>← Previous</span>{E(prev_c["title"])}</a>
    <a href="{next_c["slug"]}.html" class="next"><span>Next →</span>{E(next_c["title"])}</a>
  </nav>
</main>
<footer class="wrap footer">
  <p>© Stephen Drani · Charts are drawn from the project datasets in <a href="{GH}">this repository</a>.</p>
</footer>
<script src="../assets/vendor/chart.umd.js"></script>
<script src="../assets/data.js"></script>
<script src="../assets/app.js"></script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(ROOT, "case-studies"), exist_ok=True)
    n = len(CASES)
    for i, c in enumerate(CASES):
        with open(os.path.join(ROOT, "case-studies", c["slug"] + ".html"), "w") as f:
            f.write(page(c, CASES[(i - 1) % n], CASES[(i + 1) % n]))
    print(f"wrote {n} case studies")


if __name__ == "__main__":
    main()
