import json, os, csv

FILE = "expenses.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def add(desc, amount, category="General"):
    data = load()
    data.append({"desc": desc, "amount": float(amount), "category": category})
    save(data)
    print(f"Added: {desc} - ${amount} [{category}]")

def list_all():
    data = load()
    if not data:
        print("No expenses yet.")
        return
    for i, e in enumerate(data, 1):
        cat = e.get("category", "General")
        print(f"{i}. {e['desc']} - ${e['amount']} [{cat}]")
    print(f"Total: ${sum(e['amount'] for e in data):.2f}")
    print("\nBy category:")
    totals = {}
    for e in data:
        cat = e.get("category", "General")
        totals[cat] = totals.get(cat, 0) + e["amount"]
    for cat, total in sorted(totals.items()):
        print(f"  {cat}: ${total:.2f}")

def delete(index):
    data = load()
    if index < 1 or index > len(data):
        print(f"Error: no expense at index {index}.")
        return
    removed = data.pop(index - 1)
    save(data)
    print(f"Deleted: {removed['desc']} - ${removed['amount']}")

def export_csv(path="expenses.csv"):
    data = load()
    if not data:
        print("No expenses to export.")
        return
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["desc", "amount"])
        writer.writeheader()
        writer.writerows(data)
    print(f"Exported {len(data)} expense(s) to {path}")

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "add":
        category = sys.argv[4] if len(sys.argv) > 4 else "General"
        add(sys.argv[2], sys.argv[3], category)
    elif cmd == "list":
        list_all()
    elif cmd == "delete":
        delete(int(sys.argv[2]))
    elif cmd == "export":
        export_csv()
