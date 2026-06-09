# Expense Tracker

A simple menu-driven Expense Tracker built using Python. This project helps users record, manage, and analyze their expenses by category. Expense data is stored in a JSON file so that it remains available even after the program is closed.

## Features

* Add expenses under different categories
* View total expenses
* View category-wise expenses
* Find the highest spending category
* Edit existing expenses
* Delete expense categories
* Sort expenses from highest to lowest
* Persistent storage using JSON
* Input validation and error handling

## Technologies Used

* Python
* JSON
* File Handling
* Dictionaries
* Functions
* Exception Handling

## What I Learned

* Working with JSON files in Python
* Reading and writing data to files
* Using dictionaries for data storage
* Creating menu-driven applications
* Handling invalid user input using try-except
* Sorting data using lambda functions
* Organizing code using functions

## Project Structure

```text
expense-tracker-python/
│
├── expense_tracker.py
├── expenses.json
└── README.md
```

## How to Run

1. Make sure Python is installed on your system.
2. Download or clone the repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python expense_tracker.py
```

## Example Categories

* Food
* Travel
* Shopping
* Entertainment
* Education
* Bills

## Future Improvements

* Monthly expense reports
* Expense visualization using charts
* SQLite database integration
* GUI version using Tkinter

## Sample Output

```text
===== MENU =====
1. Add Expense
2. View Total Expense
3. View Category-wise Expense
4. Highest Expense Category
5. Edit Expense
6. Delete Expense
7. Sort Expenses
8. Exit
```
