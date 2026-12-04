import csv

reviews = [
    "excellent movie",
    "good story",
    "amazing acting",
    "happy ending",
    "poor screenplay",
    "bad movie",
    "worst acting",
    "excellent direction",
    "good music",
    "amazing visuals"
]

with open("movie_reviews.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["review"])
    w.writerows([[r] for r in reviews])

positive = {"excellent", "good", "amazing", "happy"}
negative = {"poor", "bad", "worst"}

counts = {"Positive": 0, "Negative": 0}

for r in reviews:
    s = r.lower()

    if any(w in s for w in positive):
        counts["Positive"] += 1
    elif any(w in s for w in negative):
        counts["Negative"] += 1

print("=== Sentiment Analysis ===")

for k, v in counts.items():
    print(k, ":", v)
