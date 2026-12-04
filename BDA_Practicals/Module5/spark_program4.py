import math
import re

docs = {
    "d1": "Master Services Agreement contract liability",
    "d2": "Software contract terms",
    "d3": "Liability and legal obligations",
    "d4": "Technical documentation",
    "d5": "Service agreement",
    "d6": "Legal policy document",
    "d7": "Master Services Agreement contract liability",
    "d8": "General information"
}

links = {
    "d1": ["d2", "d3"],
    "d2": ["d1"],
    "d3": ["d1"],
    "d4": ["d1"],
    "d5": ["d1"],
    "d6": ["d3"],
    "d7": [],
    "d8": ["d1"]
}

n = len(docs)
rank = {d: 1/n for d in docs}
damp = 0.85

for _ in range(100):
    new = {}

    dangling = sum(rank[d] for d in docs if not links[d])

    for d in docs:
        incoming = sum(
            rank[s] / len(links[s])
            for s in docs
            if d in links[s] and links[s]
        )

        new[d] = (1-damp)/n + damp*(incoming+dangling/n)

    if sum(abs(new[d]-rank[d]) for d in docs) < 1e-6:
        break

    rank = new

query = ["contract", "liability"]

df = {
    q: sum(q in docs[d].lower() for d in docs)
    for q in query
}

tfidf = {}

for d, text in docs.items():
    words = re.findall(r"\w+", text.lower())
    score = 0

    for q in query:
        score += (
            words.count(q) / len(words)
            * math.log(n / df[q])
        )

    tfidf[d] = score

mx_t = max(tfidf.values()) or 1
mx_r = max(rank.values()) or 1

hybrid = {
    d: 0.6 * tfidf[d] / mx_t + 0.4 * rank[d] / mx_r
    for d in docs
}

print("=== Final Hybrid Ranking ===")

for d, s in sorted(
    hybrid.items(),
    key=lambda x: x[1],
    reverse=True
):
    print(d, "-", docs[d], "-", round(s, 4))
