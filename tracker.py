import json, os

FILE = "expenses.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

def add(desc, amount):
    data = load()
    data.append({"desc": desc, "amount": float(amount)})
    save(data)
    print(f"Added: {desc} - ${amount}")

def list_all():
    data = load()
    if not data:
        print("No expenses yet.")
        return
    for i, e in enumerate(data, 1):
        print(f"{i}. {e['desc']} - ${e['amount']}")
    print(f"Total: ${sum(e['amount'] for e in data):.2f}")

def delete(index):
    data = load()
    if index < 1 or index > len(data):
        print(f"Error: no expense at index {index}.")
        return
    removed = data.pop(index - 1)
    save(data)
    print(f"Deleted: {removed['desc']} - ${removed['amount']}")

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    if cmd == "add":
        add(sys.argv[2], sys.argv[3])
    elif cmd == "list":
        list_all()
    elif cmd == "delete":
        delete(int(sys.argv[2]))
