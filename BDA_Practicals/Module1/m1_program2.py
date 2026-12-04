
import sqlite3
import json

# Student records
students = [
    (1001, "Ananya", "CSE", 9.12),
    (1002, "Rahul", "ECE", 8.45),
    (1003, "Meera", "ISE", 8.90),
    (1004, "Arjun", "ME", 7.60),
    (1005, "Kiran", "CSE", 8.75),
    (1006, "Sneha", "ECE", 8.20)
]

# Connect to SQLite database
con = sqlite3.connect("college_db.sqlite")
cur = con.cursor()

# Drop existing table if available
cur.execute("DROP TABLE IF EXISTS students")

# Create student table
cur.execute("""
CREATE TABLE students(
    id INTEGER,
    name TEXT,
    department TEXT,
    cgpa REAL
)
""")

# Insert student records
cur.executemany(
    "INSERT INTO students VALUES(?,?,?,?)",
    students
)

con.commit()

# Retrieve student records
rows = cur.execute("SELECT * FROM students").fetchall()

# Convert records into JSON format
docs = [
    {
        "student_id": r[0],
        "name": r[1],
        "department": r[2],
        "cgpa": r[3]
    }
    for r in rows
]

# Export records to JSON file
with open("students.json", "w") as f:
    json.dump(docs, f, indent=2)

# Display results
print("SQLite database created successfully.")

print("\n=== Student Records ===")

for d in docs:
    print(d)

print("\nTotal migrated records:", len(docs))
print("students.json created successfully.")

# Close database connection
con.close()
