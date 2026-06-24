# Banking Risk & Compliance Analytics Dashboard

An end-to-end data analytics project that ingests public loan data, models it using SQL, and visualizes credit risk KPIs in an interactive dashboard.

## Live Dashboard
[View the Banking Risk & Compliance Dashboard](https://datastudio.google.com/reporting/a8b2ed3d-f8a9-4324-8ca6-d53cead0d1a4)

## What it does
1. **Ingest** — Loads 32,581 real loan records from a public credit risk dataset into a SQLite database
2. **Model** — Runs SQL queries to calculate default rates, risk by loan grade, and loan intent breakdown
3. **Visualize** — Exports clean summary tables and connects them to a live Looker Studio dashboard

## Key Insights
- Overall default rate: ~22% across 32,581 loans
- Grade A loans: 10% default rate vs Grade G: 98% default rate
- Loan intent breakdown: Medical, Education, Debt Consolidation, Venture, Home Improvement, Personal

## Tech Stack
- Python 3 — data ingestion and transformation
- SQLite — relational database for SQL modeling
- SQL — aggregations, GROUP BY, default rate calculations
- Google Looker Studio — interactive dashboard and KPI visualization
- CSV — summary table exports

## Project Structure
banking-risk-dashboard/

├── load_data.py          # Ingests CSV into SQLite database
├── queries.py            # SQL analysis queries
├── export_for_powerbi.py # Exports summary tables for dashboard
├── risk_by_grade.csv     # Default rate by loan grade
├── risk_by_intent.csv    # Default rate by loan intent
└── banking_risk.db       # SQLite database
## How to Run
1. Clone this repo
2. Download the dataset from Kaggle: [Credit Risk Dataset](https://www.kaggle.com/datasets/laotse/credit-risk-dataset)
3. Place `credit_risk_dataset.csv` in the project folder
4. Run the pipeline:
python3 load_data.py
python3 queries.py
python3 export_for_powerbi.py
## What I Learned
- How to load and query real-world data using SQLite and Python
- SQL aggregations for risk analysis (default rates, GROUP BY, ROUND)
- How to build a data pipeline from raw CSV to dashboard-ready summary tables
- Connecting exported data to a BI tool for visualization