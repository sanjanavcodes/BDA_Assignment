from math import radians, sin, cos, asin, sqrt
from datetime import datetime

tx = [
    ("T1", "C1", 70000, 12.9716, 77.5946, "10:00:00"),
    ("T2", "C1", 10000, 28.6139, 77.2090, "10:03:00"),
    ("T3", "C1", 80000, 19.0760, 72.8777, "10:04:00"),
    ("T4", "C2", 5000, 12.9716, 77.5946, "11:00:00")
]

limits = {"C1": 50000, "C2": 50000}

def dist(a, b, c, d):
    R = 6371
    dlat = radians(c - a)
    dlon = radians(d - b)

    x = (
        sin(dlat / 2) ** 2
        + cos(radians(a)) * cos(radians(c))
        * sin(dlon / 2) ** 2
    )

    return 2 * R * asin(sqrt(x))


customer = "C1"
rows = [x for x in tx if x[1] == customer]

risk = 0

if len(rows) >= 3:
    maxd = max(
        dist(rows[i][3], rows[i][4], rows[j][3], rows[j][4])
        for i in range(len(rows))
        for j in range(i + 1, len(rows))
    )

    if maxd > 500:
        risk += 60

if max(x[2] for x in rows) > limits[customer]:
    risk += 40

print("Customer:", customer)
print("Risk score:", risk)
print("Fraud alert:", risk >= 60)

if risk >= 60:
    print("Alert transactions:", [x[0] for x in rows])
