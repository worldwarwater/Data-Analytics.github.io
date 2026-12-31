# Stephen Drani — Data Analytics Portfolio

**Live site with interactive charts: https://worldwarwater.github.io/Data-Analytics.github.io/**

Data analytics, visualization, and automation projects using Python, SQL, R, Excel, and BI tools.

---

## Projects

### S&P 500 Profitability Benchmarking | Financial Analyst | Python, SQL, SciPy, Looker Studio

Benchmarked the latest 10-K results (SEC EDGAR) of 493 S&P 500 companies across 11 sectors: margins, ROE, earnings quality and a DuPont breakdown of ROE drivers.

**Key Finding:** Real Estate has the highest median net margin (21.5%) but the lowest ROE (7.8%), and the 10 most profitable companies earn about 39% of all S&P 500 net income.

[View Project](finance-sp500-profitability/) | [Looker Studio Guide](finance-sp500-profitability/LOOKER_STUDIO_GUIDE.md) | [Slide Deck](finance-sp500-profitability/presentation.pptx)

---

### 155 Years of the S&P 500: Valuations vs Returns | Market Analyst | Python, NumPy, SciPy, SQL

Built an inflation-adjusted total-return index from Robert Shiller's data (1871–2026), measured bear markets, and tested whether starting valuation (CAPE) predicts the next decade's returns.

**Key Finding:** The market returned about 7.1% a year after inflation, with 62% of that from dividends. The most expensive fifth of starting valuations produced a median real return of 4.5% a year over the next 10 years, against 10.6% for the cheapest fifth.

[View Project](market-sp500-valuation-returns/) | [Looker Studio Guide](market-sp500-valuation-returns/LOOKER_STUDIO_GUIDE.md) | [Slide Deck](market-sp500-valuation-returns/presentation.pptx)

---

### Is Canada on Track for its 2030 Emissions Target? | Policy Analyst | Python, SQL, Looker Studio

Measured Canada's greenhouse-gas emissions against its 40–45% reduction target and G7 peers, decomposing the trend into population, emissions per person and fuel mix (Our World in Data).

**Key Finding:** Emissions were only 6.3% below 2005 in 2024, so hitting the target needs cuts of 7–8.5% a year. Population growth of 22.5% offset a 23.5% drop in emissions per person.

[View Project](policy-canada-emissions-target/) | [Looker Studio Guide](policy-canada-emissions-target/LOOKER_STUDIO_GUIDE.md) | [Slide Deck](policy-canada-emissions-target/presentation.pptx)

---

### NYC Taxi Operations: Demand, Congestion & Tipping | Operations Analyst | Python, SciPy, SQL, Looker Studio

Cleaned 6,286 NYC taxi trips to support fleet scheduling: when demand peaks, how congestion affects productivity, unit economics by trip length, and a tipping anomaly.

**Key Finding:** Median speed halves from 17 mph overnight to under 9 mph on weekday afternoons, while 17:00–22:00 carries 30% of demand. 46% of green-cab card trips record no tip, against 5% for yellow cabs.

[View Project](operations-nyc-taxi/) | [Looker Studio Guide](operations-nyc-taxi/LOOKER_STUDIO_GUIDE.md) | [Slide Deck](operations-nyc-taxi/presentation.pptx)

---

### Marketing Campaign Segmentation & ROI Analysis | Python, SQL, Scikit-learn, Looker Studio

Analyzed 2,240 customers (2,205 after cleaning) to identify high-value segments using RFM analysis and K-Means clustering (K=4), then measured campaign ROI across web, catalog, and store channels. Applied Chi-Square, ANOVA, T-Test, and Mann-Whitney U tests to validate segment differences. Produced 30+ visualizations and data-driven budget reallocation recommendations.

**Key Finding:** Loyal customers are 10% of the base but 21% of spend, and Champions respond to campaigns at 48% versus 11% for Hibernating customers. Store purchases showed the highest ROI under the assumed contact costs ($5 web, $15 catalog, $3 store).

[View Code](marketing-campaign-analysis/) | [View Dashboard](https://lookerstudio.google.com/s/sN0LOkumv0o)

---

### Job Market Analysis Pipeline | Python, SQL, SQLite, Looker Studio

Built an end-to-end data pipeline analyzing 2,500 synthetic data-role job postings (generated with `generate_dataset.py`) to uncover salary trends, in-demand skills, and the remote work pay gap. Designed a normalized SQLite database, wrote 10 SQL analysis queries, and validated findings with statistical tests (T-tests, ANOVA, Chi-square, Cohen's d). Generated 8 publication-quality visualizations.

**Key Finding:** ML/AI skills (TensorFlow, Spark MLlib) command $20-30K salary premiums, while remote roles pay ~$4,400 more on average but attract 59% more applicants.

[View Code](job-market-analysis/) | [View Dashboard](https://lookerstudio.google.com/s/g3VbO0T8B4c)

---

### Customer Churn Analysis & Prediction | Python, Scikit-learn, Looker Studio

Analyzed 7,043 telecom customers to identify churn drivers and built a logistic regression model (ROC-AUC ~0.84) to predict at-risk customers. Engineered features from contract type, tenure, payment method, and service bundles. Created an interactive Looker Studio dashboard for stakeholder exploration.

**Key Finding:** Month-to-month contracts churn at 43% versus 11% for one-year contracts. If moving 10% of them to annual contracts brought their churn down to the one-year rate, it would retain about $8.1K/month in revenue.

[View Code](customer-churn-analysis/) | [View Dashboard](https://lookerstudio.google.com/s/ra8vaWVRUzQ)

---

### Electricity Consumption Trend Analysis | Excel

Analyzed electricity consumption across Indian cities (2016–2019) by purpose using Pivot Tables, VLOOKUP, conditional formatting, and trend analysis. Identified the top 10 highest-consuming cities and the sectors driving usage.

[View Project Files](Excel-Project/)

---

### Fiction Book Web Scraper | Python (BeautifulSoup, Requests)

Built a scraper that walks the paginated fiction category of a practice bookstore site and extracts title, price, availability, and star rating into an analysis-ready CSV, with polite rate limiting.

[View Code](book_scraper/) | [View Data](book_scraper/fiction_books.csv)

---

### Divvy Bike-Share Analysis | R (tidyverse, ggplot2)

Comparative analysis of Divvy bike-share usage between Q1 2019 and Q1 2020, examining differences in ride behavior between casual riders and annual members. Includes data wrangling, descriptive statistics, and visualizations.

[View R Markdown](Biking_Final_Project/Biking%20Final%20Project.Rmd) | [View README](Biking_Final_Project/README.md)

---

## Tools & Technologies

- **Languages:** Python, SQL, R
- **Analysis:** Pandas, NumPy, SciPy, Scikit-learn
- **Visualization:** Matplotlib, Seaborn, Tableau, Looker Studio, Excel
- **Databases:** SQLite, Microsoft SQL Server
- **Other:** Git/GitHub, Jupyter Notebooks, BeautifulSoup

## About Me

Data Analytics professional based in Edmonton, AB with expertise in SQL, Python, and business intelligence tools. Currently completing a Bachelor of Finance at NAIT. Google certified in Data Analytics and Business Intelligence.

[LinkedIn](https://linkedin.com/in/stephen-drani-a58140232) | [GitHub](https://github.com/worldwarwater)
