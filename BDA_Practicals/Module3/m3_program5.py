import json
import datetime

portfolios = [
    {"portfolio_id": "P1001", "balance": 50000},
    {"portfolio_id": "P1002", "balance": 20000}
]

amount = 5000

source = next(x for x in portfolios if x["portfolio_id"] == "P1001")
dest = next(x for x in portfolios if x["portfolio_id"] == "P1002")

source["balance"] -= amount
dest["balance"] += amount

ledger = [
    {
        "from": "P1001",
        "to": "P1002",
        "amount": amount,
        "time": datetime.datetime.now().isoformat()
    }
]

json.dump(portfolios, open("Portfolios.json", "w"), indent=2)
json.dump(ledger, open("Ledger_Logs.json", "w"), indent=2)

print("Transfer successful.")

for p in portfolios:
    print(p["portfolio_id"], "balance: Rs.", p["balance"])

print("Ledger entry recorded:", ledger[0])
