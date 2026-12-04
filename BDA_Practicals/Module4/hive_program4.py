from collections import defaultdict

sales = [
    ("Jan", "Electronics", "North", 54500),
    ("Feb", "Electronics", "South", 61000),
    ("Mar", "Electronics", "North", 58500),
    ("Jan", "Footwear", "North", 8000),
    ("Feb", "Footwear", "South", 8000),
    ("Mar", "Clothing", "North", 12500)
]

month = defaultdict(int)
category = defaultdict(int)

for m, c, r, v in sales:
    month[m] += v
    category[c] += v

print("=== Revenue by Month ===")

for m, v in month.items():
    print(m, "Rs.", v)

print("\n=== Revenue by Category ===")

for c, v in category.items():
    print(c, "Rs.", v)

rolling = []
total = 0

for m in ["Jan", "Feb", "Mar"]:
    total += month[m]
    rolling.append((m, total))

print("\n=== Rolling Revenue ===")

for m, v in rolling:
    print(m, "Rs.", v)
