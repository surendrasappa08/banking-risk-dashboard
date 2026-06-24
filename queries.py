import sqlite3

conn = sqlite3.connect("banking_risk.db")
cursor = conn.cursor()

# Query 1: How many loans total?
print("=== TOTAL LOANS ===")
result = cursor.execute("SELECT COUNT(*) FROM loans").fetchone()
print(f"Total loans: {result[0]}")

# Query 2: How many defaulted?
print("\n=== DEFAULT RATE ===")
result = cursor.execute("""
    SELECT 
        loan_status,
        COUNT(*) as count
    FROM loans
    GROUP BY loan_status
""").fetchall()
for row in result:
    status = "Defaulted" if row[0] == 1 else "Paid Back"
    print(f"{status}: {row[1]}")

# Query 3: Default rate by loan grade
print("\n=== DEFAULT RATE BY LOAN GRADE ===")
result = cursor.execute("""
    SELECT 
        loan_grade,
        COUNT(*) as total,
        SUM(loan_status) as defaults,
        ROUND(SUM(loan_status) * 100.0 / COUNT(*), 1) as default_rate_pct
    FROM loans
    GROUP BY loan_grade
    ORDER BY loan_grade
""").fetchall()
for row in result:
    print(f"Grade {row[0]}: {row[2]} defaults out of {row[1]} ({row[3]}%)")

conn.close()