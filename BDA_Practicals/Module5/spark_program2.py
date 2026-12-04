from collections import Counter

visits = [
    "/home"
] * 6 + [
    "/products"
] * 5 + [
    "/cart"
] * 4 + [
    "/login"
] * 3 + [
    "/contact"
] * 2 + [
    "/about"
]

counts = Counter(visits)

print("=== Top 5 Most Visited Pages ===")

for page, count in counts.most_common(5):
    print(page, ":", count, "visits")
