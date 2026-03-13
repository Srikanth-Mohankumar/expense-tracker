# Expense Tracker

A simple CLI expense tracker in Python.

## Usage

```bash
# Add an expense (category is optional, defaults to "General")
python tracker.py add "Coffee" 3.50
python tracker.py add "Coffee" 3.50 Food

# List all expenses with per-category totals
python tracker.py list

# Delete an expense by index (1-based)
python tracker.py delete 2

# Export all expenses to expenses.csv
python tracker.py export
```
