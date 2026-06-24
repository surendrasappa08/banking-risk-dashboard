import sqlite3
import csv

conn = sqlite3.connect("banking_risk.db")
cursor = conn.cursor()

# Export 1: Default rate by loan grade
result = cursor.execute("""
    SELECT 
        loan_grade,
        COUNT(*) as total_loans,
        SUM(loan_status) as total_defaults,
        ROUND(SUM(loan_status) * 100.0 / COUNT(*), 1) as default_rate_pct,
        ROUND(AVG(loan_int_rate), 2) as avg_interest_rate,
        ROUND(AVG(loan_amnt), 0) as avg_loan_amount
    FROM loans
    GROUP BY loan_grade
    ORDER BY loan_grade
""").fetchall()

with open("risk_by_grade.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["loan_grade", "total_loans", "total_defaults", 
                     "default_rate_pct", "avg_interest_rate", "avg_loan_amount"])
    writer.writerows(result)

# Export 2: Default rate by loan intent
result = cursor.execute("""
    SELECT 
        loan_intent,
        COUNT(*) as total_loans,
        SUM(loan_status) as total_defaults,
        ROUND(SUM(loan_status) * 100.0 / COUNT(*), 1) as default_rate_pct
    FROM loans
    GROUP BY loan_intent
    ORDER BY default_rate_pct DESC
""").fetchall()

with open("risk_by_intent.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["loan_intent", "total_loans", "total_defaults", "default_rate_pct"])
    writer.writerows(result)

print("Exported: risk_by_grade.csv and risk_by_intent.csv")
conn.close()