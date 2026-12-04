
import re
from collections import Counter

# Sample social media posts
posts = [
    "#bigdata #hadoop #fun",
    "#spark #bigdata #ai",
    "#hadoop #fun #bigdata",
    "#python #data #spark",
    "#fun #hadoop #cloud",
    "#bigdata #analytics #fun",
    "#ai #data #bigdata",
    "#hadoop #cloud #spark",
    "#fun #python #bigdata",
    "#analytics #hadoop",
    "#spark #ai",
    "#data #fun"
]

# Extract hashtags
hashtags = []

for post in posts:
    hashtags.extend(re.findall(r"#\w+", post.lower()))

# Count hashtag frequency
counts = Counter(hashtags)

# Display results
print("Total posts:", len(posts))
print("Total hashtag occurrences:", len(hashtags))
print("Distinct hashtags:", len(counts))

print("\n=== Hashtag Frequency ===")

for tag, count in counts.most_common():
    print(tag, ":", count)

