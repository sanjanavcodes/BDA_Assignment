
import json

# Create book records
books = [
    {
        "book_id": "B101",
        "title": "Database System Concepts",
        "author": "Abraham Silberschatz",
        "category": "Database",
        "year": 2019
    },
    {
        "book_id": "B102",
        "title": "Python for Data Analysis",
        "author": "Wes McKinney",
        "category": "Programming",
        "year": 2022
    },
    {
        "book_id": "B103",
        "title": "Big Data Fundamentals",
        "author": "Thomas Erl",
        "category": "Big Data",
        "year": 2020
    },
    {
        "book_id": "B104",
        "title": "Operating System Concepts",
        "author": "Abraham Silberschatz",
        "category": "Operating Systems",
        "year": 2018
    }
]

# Save books into JSON file
with open("Books.json", "w") as f:
    json.dump(books, f, indent=2)

print("Books collection created successfully.")
print("\n=== All Book Records ===")

# Read and display all books
for b in books:
    print(b)

# Update author name of book B103
for b in books:
    if b["book_id"] == "B103":
        b["author"] = "Thomas Erl and Wajid Khattak"

print("\nAuthor name updated successfully.")
print("\n=== Updated Book B103 ===")

print(next(b for b in books if b["book_id"] == "B103"))

# Delete book B104
books = [b for b in books if b["book_id"] != "B104"]

# Save updated records
with open("Books.json", "w") as f:
    json.dump(books, f, indent=2)

print("\nBook B104 deleted successfully.")
print("\n=== Remaining Book Records ===")

for b in books:
    print(b)

print("\nTotal remaining books:", len(books))
print("\nProgram 1 completed successfully!")

