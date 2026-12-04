import csv

employees = [
    ("E101", "Rahul", "CSE", 60000),
    ("E102", "Anil", "ECE", 75000),
    ("E103", "Sneha", "ISE", 55000),
    ("E104", "Kiran", "ME", 45000)
]

with open("Employee.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "name", "department", "salary"])
    w.writerows(employees)

print("=== Employees with Salary > Rs. 50,000 ===")

for e in employees:
    if e[3] > 50000:
        print(e[1], "- Rs.", e[3])
