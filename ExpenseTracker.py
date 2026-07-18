import json
import os
from datetime import datetime

data_file = "expenses.json"

def load_data():
    if not os.path.exists(data_file):
        return [], 1
    with open(data_file, "r") as f:
        data = json.load(f)
    return data.get("expenses", []), data.get("next_id", 1)

def save_data(expenses, next_id):
    with open(data_file, "w") as f:
        json.dump({"expenses": expenses, "next_id": next_id}, f, indent=2)

def add_expense(description, amount, category="general"):
    expenses, next_id = load_data()
    if not description or amount <= 0:
        raise ValueError("Description must be provided and amount must be positive.")
    expense = {
        "id": next_id,
        "description": description,
        "amount": float(amount),
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    expenses.append(expense)
    save_data(expenses, next_id + 1)
    print(f"Expense added successfully (ID: {next_id})")

def update_expense(exp_id, description=None, amount=None, category=None):
    expenses, next_id = load_data()
    for expense in expenses:
        if expense["id"] == exp_id:
            if description is not None:
                expense["description"] = description
            if amount is not None:
                if amount <= 0:
                    raise ValueError("Amount must be positive.")
                expense["amount"] = float(amount)
            if category is not None:
                expense["category"] = category
            save_data(expenses, next_id)
            print(f"Expense (ID: {exp_id}) updated successfully")
            return
    print(f"Expense with ID {exp_id} not found.")

def delete_expense(exp_id):
    expenses, next_id = load_data()
    new_expenses = [expense for expense in expenses if expense["id"] != exp_id]
    if len(new_expenses) == len(expenses):
        print(f"Expense with ID {exp_id} not found.")
        return
    save_data(new_expenses, next_id)
    print(f"Expense (ID: {exp_id}) deleted successfully")

def list_expenses():
    expenses, _ = load_data()
    if not expenses:
        print("No expenses recorded.")
        return
    for expense in expenses:
        print(f"ID: {expense['id']}, Description: {expense['description']}, Amount: {expense['amount']}, Category: {expense['category']}, Date: {expense['date']}")

def summary_expenses(month=None):
    expenses, _ = load_data()
    total = 0.0
    current_year = datetime.now().year
    for exp in expenses:
        exp_date = datetime.strptime(exp["date"], "%Y-%m-%d %H:%M:%S")
        if month is not None:
            if exp_date.month == month and exp_date.year == current_year:
                total += exp["amount"]
        else:
            total += exp["amount"]

    if month is None:
        print(f"Total expenses: {total:.2f}")
    else:
        month_name = datetime(1900, month, 1).strftime('%B')
        print(f"Total expenses for {month_name}: {total:.2f}")

# CLI interface
import argparse

def main():
    parser = argparse.ArgumentParser(description="Expense Tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)
    add_parser.add_argument("--category", default="General")

    # Update
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--id", type=int, required=True)
    update_parser.add_argument("--description")
    update_parser.add_argument("--amount", type=float)
    update_parser.add_argument("--category")

    # Delete
    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("--id", type=int, required=True)

    # List
    list_parser = subparsers.add_parser("list")

    # Summary
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month", type=int, choices=range(1,13))

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.description, args.amount, args.category)
    elif args.command == "update":
        update_expense(args.id, args.description, args.amount, args.category)
    elif args.command == "delete":
        delete_expense(args.id)
    elif args.command == "list":
        list_expenses()
    elif args.command == "summary":
        summary_expenses(args.month)

if __name__ == "__main__":
    main()



""""
example usage:
python expense_tracker.py add --description "Lunch" --amount 20
python expense_tracker.py add --description "Dinner" --amount 10 --category Food
python expense_tracker.py list
python expense_tracker.py summary
python expense_tracker.py summary --month 7   # if current month is July
python expense_tracker.py update --id 1 --description "Brunch" --amount 15
python expense_tracker.py delete --id 2
""" 