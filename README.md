# Expense Tracker

A simple command-line expense tracker written in Python. This script stores expenses in a local JSON file and supports adding, updating, deleting, listing, and summarizing expenses.

## Features

- Add new expenses with description, amount, and category
- Update existing expenses by ID
- Delete expenses by ID
- List all recorded expenses
- Show total expenses or total for a specific month
- Stores data in `expenses.json`

## Requirements

- Python 3.7+

## Usage

Run the script from the project folder:

```bash
python ExpenseTracker.py <command> [options]
```

### Commands

- `add` — add a new expense
- `update` — update an existing expense
- `delete` — delete an expense
- `list` — list all expenses
- `summary` — show total expenses

### Examples

Add a new expense:

```bash
python ExpenseTracker.py add --description "Lunch" --amount 20 --category Food
```

List all expenses:

```bash
python ExpenseTracker.py list
```

Show total expenses for the current year:

```bash
python ExpenseTracker.py summary
```

Show total expenses for a specific month (July):

```bash
python ExpenseTracker.py summary --month 7
```

Update an expense:

```bash
python ExpenseTracker.py update --id 1 --description "Brunch" --amount 15 --category Food
```

Delete an expense:

```bash
python ExpenseTracker.py delete --id 2
```

## Data Storage

The app stores expenses in `expenses.json` in the same folder as the script. Each entry includes:

- `id`
- `description`
- `amount`
- `category`
- `date`

## Notes

- Amount must be a positive number
- Description is required when adding a new expense
- Summary month filtering uses the current year only

https://roadmap.sh/projects/expense-tracker
