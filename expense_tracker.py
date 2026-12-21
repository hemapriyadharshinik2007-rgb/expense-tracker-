import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.json")

def load_expenses():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []

def save_expenses(expenses):
    DATA_FILE.write_text(json.dumps(expenses, indent=2))

def add_expense(amount: float, category: str, note: str):
    expenses = load_expenses()
    expenses.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "amount": amount,
        "category": category,
        "note": note,
    })
    save_expenses(expenses)
    print(f"Added ₹{amount:.2f} under [{category}]")

def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    total = sum(e["amount"] for e in expenses)
    by_cat = {}
    for e in expenses:
        by_cat[e["category"]] = by_cat.get(e["category"], 0) + e["amount"]
    print(f"\nTotal Spent: ₹{total:.2f}")
    for cat, amt in by_cat.items():
        print(f" - {cat}: ₹{amt:.2f}")

if __name__ == "__main__":
    while True:
        choice = input("\n[1] Add  [2] Summary  [3] Exit: ").strip()
        if choice == "1":
            amt = float(input("Amount: "))
            cat = input("Category (Food/Travel/Other): ").strip() or "Other"
            note = input("Note: ").strip()
            add_expense(amt, cat, note)
        elif choice == "2":
            show_summary()
        elif choice == "3":
            break
