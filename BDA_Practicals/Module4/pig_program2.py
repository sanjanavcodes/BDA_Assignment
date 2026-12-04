import csv

sales = [
    ("Mobile", 25000),
    ("Laptop", 55000),
    ("Book", 5000),
    ("Watch", 15000)
]

with open("sales.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["product", "sales"])
    w.writerows(sales)

print("=== Products with Sales > Rs. 10,000 ===")

for product, amount in sales:
    if amount > 10000:
        print(product, "Rs.", amount)
