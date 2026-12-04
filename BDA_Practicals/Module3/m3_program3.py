import json

products=[
{"id":"P1","name":"Laptop","category":"Electronics","price":50000,"stock":5,"warranty":2},
{"id":"P2","name":"Mobile","category":"Electronics","price":20000,"stock":8,"warranty":1},
{"id":"P3","name":"Shirt","category":"Apparel","price":1500,"stock":20,"size":"M"},
{"id":"P4","name":"Shoes","category":"Apparel","price":2500,"stock":12,"size":9},
{"id":"P5","name":"Milk","category":"Fresh Groceries","price":50,"stock":100,"expiry":"2026-12-01"}
]

with open("Products.json","w") as f:
    json.dump(products,f,indent=2)

print("=== Products with Warranty ===")

for p in products:
    if "warranty" in p:
        print(p["name"],p["warranty"],"years")

print("\n=== Apparel Products ===")

for p in products:
    if p["category"]=="Apparel":
        print(p["name"],p["price"])

value=sum(p["price"]*p["stock"] for p in products)

print("\nTotal inventory stock valuation: Rs.",value)
