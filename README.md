# 📊 Tech Job Market & Skills Demand Analysis

An end-to-end Data Analytics project extracting technical skills demand, salary distributions, and geographic opportunities from job market data using Python, SQL, and Power BI.

---

## 🖼️ Dashboard Preview

![Power BI Dashboard](dashboard_screenshot.png)

---

## 🎯 Problem Statement
Freshers entering the Data Analytics job market often struggle to identify which skills to prioritize. This project analyzes job postings to answer:
1. What are the top technical skills required by employers?
2. Which locations offer the highest job availability and salary ranges?

---

## 🛠️ Tools & Tech Stack
* **Python (Pandas):** Data cleaning and skill extraction.
* **SQL (SQLite):** Querying structured data for aggregated skill counts and location insights.
* **Power BI:** Building interactive dashboard visualizations.
* **Git & GitHub:** Documentation and portfolio showcase.

---

## 🔍 Key Insights
* **SQL in High Demand:** SQL appeared across job postings, making it the most essential core skill for entry-level analysts.
* **Python & Power BI Lead Visualizations:** Python and Power BI form the primary secondary toolkit required by top recruiters.
* **Top Hiring Hubs:** High volume of postings concentrated in Pune, Hyderabad, Remote, and Bengaluru.

---

## 📂 Project Structure
```text
├── 01_fetch_jobs.py              # Script to generate job market dataset
├── 02_clean_data.py              # Data cleaning and skill extraction script
├── 03_sql_analysis.py            # SQLite database creation & SQL queries
├── cleaned_job_market_data.csv   # Cleaned dataset
├── Job_Market_Dashboard.pbix     # Power BI report file
└── dashboard_screenshot.png      # Dashboard visual preview
