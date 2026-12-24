"""Week 4: Expense tracker that saves its data to a CSV file."""

import calendar
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount"]

# 17 sample expenses for November 2026: (date, category, amount in Rs.)
SAMPLE_EXPENSES = [
    ("2026-11-02", "Food", 250), ("2026-11-03", "Transport", 120),
    ("2026-11-04", "Food", 180), ("2026-11-05", "Shopping", 1500),
    ("2026-11-07", "Bills", 650), ("2026-11-08", "Food", 320),
    ("2026-11-09", "Entertainment", 400), ("2026-11-10", "Transport", 90),
    ("2026-11-12", "Food", 210), ("2026-11-14", "Education", 1200),
    ("2026-11-15", "Shopping", 899), ("2026-11-17", "Transport", 150),
    ("2026-11-19", "Food", 275), ("2026-11-21", "Entertainment", 350),
    ("2026-11-24", "Bills", 480), ("2026-11-27", "Food", 300),
    ("2026-11-29", "Health", 520),
]


def load_expenses():
    """Read all expenses from the CSV file (empty list if no file yet)."""
    expenses = []
    if not os.path.exists(FILE_NAME):
        return expenses
    with open(FILE_NAME, newline="") as file:
        for row in csv.DictReader(file):
            expenses.append({
                "date": row["date"],
                "category": row["category"],
                "amount": float(row["amount"]),
            })
    return expenses


def save_expenses(expenses):
    """Write all expenses to the CSV file (replaces the old content)."""
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for item in expenses:
            writer.writerow({
                "date": item["date"],
                "category": item["category"],
                "amount": f"{item['amount']:.2f}",
            })


def is_valid_date(text, date_format="%Y-%m-%d"):
    """Return True if the text matches the given date format."""
    try:
        datetime.strptime(text, date_format)
        return True
    except ValueError:
        return False


def add_expense(expenses):
    """Ask for date, category and amount, then add and save the expense."""
    date = input("Enter date (YYYY-MM-DD): ").strip()
    if not is_valid_date(date):
        print("Invalid date. Use the format YYYY-MM-DD.")
        return
    category = input("Enter category: ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return
    try:
        amount = float(input("Enter amount (Rs.): ").strip())
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    if amount <= 0:
        print("Amount must be greater than 0.")
        return
    expenses.append({"date": date, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added and saved to", FILE_NAME)


def view_expenses(expenses):
    """Print all expenses in date order with the grand total."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"{'No.':<5}{'Date':<12}{'Category':<15}{'Amount':>10}")
    print("-" * 42)
    ordered = sorted(expenses, key=lambda item: item["date"])
    for number, item in enumerate(ordered, start=1):
        print(f"{number:<5}{item['date']:<12}{item['category']:<15}"
              f"{item['amount']:>10.2f}")
    print("-" * 42)
    total = sum(item["amount"] for item in expenses)
    print(f"{len(expenses)} expenses, total Rs. {total:.2f}")


def category_totals(expenses):
    """Return a dictionary {category: total amount spent}."""
    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + item["amount"]
    return totals


def show_category_totals(expenses):
    """Print the total per category with its share and a text bar."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    totals = category_totals(expenses)
    grand_total = sum(totals.values())
    print(f"{'Category':<15}{'Total':>10}{'Share':>8}")
    print("-" * 42)
    for category in sorted(totals, key=totals.get, reverse=True):
        share = totals[category] / grand_total * 100
        bar = "#" * round(share / 4)
        print(f"{category:<15}{totals[category]:>10.2f}{share:>7.1f}%  {bar}")


def monthly_summary(expenses):
    """Print total, highest category and averages for one month."""
    month = input("Enter month (YYYY-MM): ").strip()
    if not is_valid_date(month, "%Y-%m"):
        print("Invalid month. Use the format YYYY-MM.")
        return
    month_expenses = [e for e in expenses if e["date"].startswith(month)]
    if not month_expenses:
        print("No expenses found for", month)
        return
    year, month_number = int(month[:4]), int(month[5:])
    days_in_month = calendar.monthrange(year, month_number)[1]
    totals = category_totals(month_expenses)
    total = sum(totals.values())
    highest = max(totals, key=totals.get)
    spending_days = len({e["date"] for e in month_expenses})
    print(f"----- Summary for {month} -----")
    print(f"Total spent          : Rs. {total:.2f}")
    print(f"Highest category     : {highest} (Rs. {totals[highest]:.2f})")
    print(f"Average per day      : Rs. {total / days_in_month:.2f} "
          f"({days_in_month} days)")
    print(f"Average per spend day: Rs. {total / spending_days:.2f} "
          f"({spending_days} days)")


def load_sample_data(expenses):
    """Add the sample expenses that are not already saved."""
    existing = {(e["date"], e["category"], e["amount"]) for e in expenses}
    added = 0
    for date, category, amount in SAMPLE_EXPENSES:
        if (date, category, float(amount)) not in existing:
            expenses.append(
                {"date": date, "category": category, "amount": float(amount)}
            )
            added += 1
    save_expenses(expenses)
    print(f"Added {added} sample expenses and saved them.")


def show_menu():
    """Print the menu options."""
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. View all expenses")
    print("3. Total per category")
    print("4. Monthly summary")
    print("5. Load sample data")
    print("6. Exit")


def main():
    """Load saved data, then repeat the menu until the user exits."""
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} expenses from {FILE_NAME}")
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_category_totals(expenses)
        elif choice == "4":
            monthly_summary(expenses)
        elif choice == "5":
            load_sample_data(expenses)
        elif choice == "6":
            print("Goodbye! Your expenses are saved in", FILE_NAME)
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
