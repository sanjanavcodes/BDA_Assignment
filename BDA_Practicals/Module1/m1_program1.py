
import csv
import json
from collections import defaultdict

# Customer details
customers = [
    {"name": "Asha", "age": 24, "membership": "Gold"},
    {"name": "Ravi", "age": 30, "membership": "Silver"},
    {"name": "Meera", "age": 27, "membership": "Gold"},
    {"name": "Kiran", "age": 35, "membership": "Bronze"},
    {"name": "Anil", "age": 23, "membership": "Silver"},
    {"name": "Sneha", "age": 29, "membership": "Bronze"}
]

# Transaction details
transactions = [
    {"id": "T5001", "amount": 2500, "status": "Success"},
    {"id": "T5002", "amount": 3200, "status": "Success"},
    {"id": "T5003", "amount": 4595, "status": "Success", "coupon": "FESTIVE10"},
    {"id": "T5004", "amount": 1800, "status": "Failed"}
]

# Customer reviews
reviews = [
    "Excellent product and fast delivery",
    "Good quality",
    "Amazing service",
    "Very happy with purchase",
    "Poor packaging"
]

# Create customers CSV file
with open("customers.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=customers[0].keys())
    w.writeheader()
    w.writerows(customers)

# Create transactions JSON file
with open("transactions.json", "w") as f:
    json.dump(transactions, f, indent=2)

# Create reviews text file
with open("reviews.txt", "w") as f:
    f.write("\n".join(reviews))

# Customer membership-wise analysis
groups = defaultdict(list)

for c in customers:
    groups[c["membership"]].append(c["age"])

print("=== CUSTOMER ANALYSIS ===")

for m, ages in groups.items():
    print(m, "Average Age:", sum(ages) / len(ages))

# Successful transaction analysis
successful = [t for t in transactions if t["status"] == "Success"]

print("\nSuccessful transactions:", len(successful))
print("Total revenue:", sum(t["amount"] for t in successful))

for t in transactions:
    if "coupon" in t:
        print("Coupon used in", t["id"], ":", t["coupon"])

# Sentiment analysis of reviews
positive = ["excellent", "good", "amazing", "happy"]
negative = ["poor", "bad", "worst"]

pos = neg = 0

for r in reviews:
    s = r.lower()

    if any(w in s for w in positive):
        pos += 1
    elif any(w in s for w in negative):
        neg += 1

print("\nPositive reviews:", pos)
print("Negative reviews:", neg)
