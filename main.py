import csv, json, argparse
from collections import defaultdict

def load_balances(path):
    out = defaultdict(float)
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            asset = row["asset"].strip().upper()
            amount = float(row["amount"])
            out[asset] += amount
    return dict(out)

def load_prices(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--balances", default="balances.csv")
    p.add_argument("--prices", default="prices.json")
    args = p.parse_args()

    balances = load_balances(args.balances)
    prices = load_prices(args.prices)

    total = 0.0
    print("ASSET   AMOUNT        PRICE USD     VALUE USD")
    print("-----   ------------  -----------   ----------")
    for a, amt in sorted(balances.items()):
        price = float(prices.get(a, 0.0))
        value = amt * price
        total += value
        print(f"{a:<6}  {amt:>12,.6f}  {price:>11,.4f}   {value:>10,.2f}")
    print("-"*50)
    print(f"{'TOTAL':<6}  {'':>12}  {'':>11}   {total:>10,.2f}")

if __name__ == "__main__":
    main()
