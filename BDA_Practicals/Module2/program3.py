
from collections import Counter

# Call Detail Records
cdr = [
    ("C1", "TWR101", "Dropped"),
    ("C2", "TWR310", "Dropped"),
    ("C3", "TWR101", "Dropped"),
    ("C4", "TWR205", "Completed"),
    ("C5", "TWR310", "Dropped"),
    ("C6", "TWR101", "Dropped"),
    ("C7", "TWR411", "Completed"),
    ("C8", "TWR310", "Dropped"),
    ("C9", "TWR101", "Completed"),
    ("C10", "TWR205", "Completed"),
    ("C11", "TWR310", "Dropped"),
    ("C12", "TWR101", "Dropped"),
    ("C13", "TWR411", "Completed"),
    ("C14", "TWR205", "Completed"),
    ("C15", "TWR101", "Completed"),
    ("C16", "TWR310", "Dropped")
]

# Count dropped calls tower-wise
dropped = Counter(
    tower for _, tower, status in cdr
    if status == "Dropped"
)

# Display results
print("Total CDR records:", len(cdr))
print("Total dropped calls:", sum(dropped.values()))

print("\n=== Dropped Calls by Tower ===")

for tower, count in dropped.items():
    print(tower, ":", count)

# Identify tower with highest dropped calls
print("\nHighest dropped-call towers:")

m = max(dropped.values())

for t, c in dropped.items():
    if c == m:
        print(t, c)
