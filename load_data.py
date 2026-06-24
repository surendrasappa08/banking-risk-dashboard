import csv
import sqlite3

# Create database
conn = sqlite3.connect("banking_risk.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
DROP TABLE IF EXISTS loans;
""")

cursor.execute("""
CREATE TABLE loans (
    person_age INTEGER,
    person_income INTEGER,
    person_home_ownership TEXT,
    person_emp_length REAL,
    loan_intent TEXT,
    loan_grade TEXT,
    loan_amnt INTEGER,
    loan_int_rate REAL,
    loan_status INTEGER,
    loan_percent_income REAL,
    cb_default_on_file TEXT,
    cb_cred_hist_length INTEGER
);
""")

# Load CSV into table
with open("credit_risk_dataset.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute("""
            INSERT INTO loans VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            row["person_age"], row["person_income"],
            row["person_home_ownership"], row["person_emp_length"],
            row["loan_intent"], row["loan_grade"],
            row["loan_amnt"], row["loan_int_rate"],
            row["loan_status"], row["loan_percent_income"],
            row["cb_person_default_on_file"],
            row["cb_person_cred_hist_length"]
        ))

conn.commit()
print(f"Done! Rows loaded: {cursor.execute('SELECT COUNT(*) FROM loans').fetchone()[0]}")
conn.close()