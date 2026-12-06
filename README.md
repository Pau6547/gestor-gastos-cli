# Expense & Income Tracker (CLI)

A simple command-line Python application to track personal income and expenses, calculate the total balance, and automatically persist records in a local JSON file.

> **Note:** This project was written **100% by hand from scratch** as a practical exercise to refresh Python fundamentals before moving on to data and AI projects.

## Features

- Record income (`i`) and expenses (`e`) with an amount and a justification.
- Validate numeric input with `try/except` to prevent crashes on invalid values.
- Display all records numbered along with total income, total expenses, and current balance.
- Delete individual records by number.
- Automatic persistence in `data.json` (created automatically as an empty list if it does not exist).

## Concepts Practiced

- Python lists and dictionaries
- Loops (`while`, `for`, `enumerate`) and conditionals (`if/elif/else`)
- Functions, parameters, `return`, and variable scope
- Error handling (`try/except`)
- File I/O with `with` and the `json` module
- Version control with Git/GitHub and project management with `uv`

## How to Run

Requirements: Python 3.12+ (or `uv`).

```bash
# Using uv
uv run main.py

# Or directly with Python
python3 main.py
```

## Menu Options

| Key | Action |
| :---: | :--- |
| `i` | Add an income entry |
| `e` | Add an expense entry |
| `v` | View all records and total balance |
| `d` | Delete a record |
| `q` | Save and quit |
