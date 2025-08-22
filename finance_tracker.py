import json
from dataclasses import dataclass, asdict
from typing import List
from datetime import datetime
from collections import defaultdict

# Define a transaction structure
@dataclass
class Transaction:
    date: str       # format: YYYY-MM-DD
    category: str   # e.g., Food, Rent
    amount: float   # positive = income, negative = expense
    description: str

# Data store
transactions: List[Transaction] = []

# ========== File I/O ==========

def save_to_file(filename="finance_data.json"):
    with open(filename, "w") as f:
        json.dump([asdict(t) for t in transactions], f, indent=4)

def load_from_file(filename="finance_data.json"):
    global transactions
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            transactions = [Transaction(**item) for item in data]
            print(f"Loaded {len(transactions)} transactions.")
    except FileNotFoundError:
        print("No existing data file found. Starting fresh.")

# ========== Transaction Operations ==========

def add_transaction():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (e.g., Food, Rent, Salary): ")
    amount = float(input("Enter amount (positive = income, negative = expense): "))
    description = input("Enter description: ")
    transactions.append(Transaction(date, category, amount, description))
    print("Transaction added.")

def view_transactions():
    for t in transactions:
        print(f"{t.date} | {t.category:<10} | {t.amount:>8.2f} | {t.description}")

def filter_expenses_over(amount_threshold=100):
    print(f"Expenses over ${amount_threshold}:")
    for t in transactions:
        if t.amount < 0 and abs(t.amount) > amount_threshold:
            print(f"{t.date} | {t.category:<10} | {t.amount:>8.2f} | {t.description}")

def sort_transactions():
    print("Sort by: 1) Date  2) Amount  3) Category")
    choice = input("Enter choice: ")
    if choice == "1":
        transactions.sort(key=lambda x: x.date)
    elif choice == "2":
        transactions.sort(key=lambda x: x.amount)
    elif choice == "3":
        transactions.sort(key=lambda x: x.category)
    else:
        print("Invalid choice.")
    print("Transactions sorted.")

def search_by_category():
    keyword = input("Enter category to search: ").lower()
    matches = [t for t in transactions if keyword in t.category.lower()]
    print(f"Found {len(matches)} transactions:")
    for t in matches:
        print(f"{t.date} | {t.category:<10} | {t.amount:>8.2f} | {t.description}")

# ========== Reporting ==========

def monthly_spending_chart():
    monthly_totals = defaultdict(float)
    for t in transactions:
        if t.amount < 0:  # only expenses
            month = t.date[:7]  # YYYY-MM
            monthly_totals[month] += abs(t.amount)

    print("\nMonthly Spending Chart:")
    for month in sorted(monthly_totals):
        total = monthly_totals[month]
        bar = '#' * int(total // 10)
        print(f"{month}: ${total:>8.2f} | {bar}")

def view_summary():
    income = sum(t.amount for t in transactions if t.amount > 0)
    expenses = sum(t.amount for t in transactions if t.amount < 0)
    savings = income + expenses
    print("\n==== Financial Summary ====")
    print(f"Total Income : ${income:.2f}")
    print(f"Total Expense: ${-expenses:.2f}")
    print(f"Savings      : ${savings:.2f}")

# ========== Menu ==========

def main():
    load_from_file()
    while True:
        print("\n===== Personal Finance Tracker =====")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Filter Expenses > $100")
        print("4. Sort Transactions")
        print("5. Search by Category")
        print("6. View Monthly Spending Chart")
        print("7. View Summary")
        print("8. Save & Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            filter_expenses_over(100)
        elif choice == "4":
            sort_transactions()
        elif choice == "5":
            search_by_category()
        elif choice == "6":
            monthly_spending_chart()
        elif choice == "7":
            view_summary()
        elif choice == "8":
            save_to_file()
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
