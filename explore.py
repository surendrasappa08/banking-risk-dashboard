import csv

with open("credit_risk_dataset.csv", "r") as file:
    reader = csv.reader(file)
    headers = next(reader)
    first_row = next(reader)

print("COLUMNS:")
for i, col in enumerate(headers):
    print(f"  {i+1}. {col}")

print("\nFIRST ROW OF DATA:")
for i, val in enumerate(first_row):
    print(f"  {headers[i]}: {val}")