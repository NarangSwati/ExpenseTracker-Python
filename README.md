# Expense Tracker (Python CLI)

A beginner-friendly Python project to **track personal expenses** via a command-line interface.
This project helps you practice **core Python**, **file I/O**, **modular design**, and **unit testing**.

---

## ✅ Features
- Add an expense (amount, category, date, note)
- List expenses (optionally filter by date range)
- Show summary by category
- Store data in **CSV**
- Includes **unit tests** using `pytest`

---

## 📂 Project Structure
```
expense-tracker/
├─ README.md
├─ requirements.txt
├─ expenses/
│  ├─ __init__.py
│  ├─ cli.py
│  ├─ logic.py
│  ├─ models.py
│  ├─ storage.py
│  └─ utils.py
├─ tests/
│  ├─ test_logic.py
└─ expenses.csv
```

---

## ⚙️ Setup Instructions
1. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```
   Activate it:
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
   - Windows (PowerShell):
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
     > If blocked, use:
     ```powershell
     Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
     ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
    >if pip.exe failed due to access denied:
    
    >>If you are in a venv:

    ```python -m pip install -r requirements.txt```

    >>If activation is blocked, call the venv’s Python explicitly:

    ```.\.venv\Scripts\python.exe -m pip install -r requirements.txt```

**Purpose of __init__.py:

Marks a directory as a Python package

When Python sees __init__.py inside a folder, it treats that folder as a package.
This allows you to import modules from that folder


**Exe faild due to access denied
Using as a Python module avoids any exe restrictions and ensures you use the venv’s interpreter:

If your venv is active:
```python -m black . ```

If activation is blocked, call the venv interpreter directly:

```.\.venv\Scripts\python.exe -m black .```


**Every Python module has a built-in variable called __name__.

When you run a file directly (e.g., python my_script.py), Python sets __name__ in that file to the string "__main__".
When a file is imported as a module (e.g., import my_script), Python sets __name__ in that file to the module’s name (e.g., "my_script").

When you use -m, Python locates the module and executes it as a script, setting __name__ to "__main__" inside that module—so the guard still works, and main() runs.

---

## ▶️ How to Run
Run from the **project root**:
```bash
# Add an expense
python -m expenses.cli add 12.5 groceries --note "milk"

# List all expenses
python -m expenses.cli list

# List expenses in a date range
python -m expenses.cli list --start 2025-12-01 --end 2025-12-31

# Show summary
python -m expenses.cli summary
```

---

## 🧪 Run Tests
```bash
pytest -q
```

---

## 🛠 Requirements
```
pytest
black
flake8
```

---

## 🔍 Notes
- Ensure you run commands from the **project root** so relative imports work.
- If using Python < 3.10, replace `date | None` with `Optional[date]` and import `Optional` from `typing`.

---

## 🚀 Stretch Goals
- Add **JSON storage** option
- Generate **monthly reports** using `pandas`
- Visualize spending with **matplotlib**
- Package for PyPI with `pyproject.toml`

## Script Entry Point Explained
In Python, the pattern:
```if __name__ == "__main__":    main()```

is used to define a script entry point. Here’s what it means:

Every Python file has a built-in variable __name__.
When you run a file directly (e.g., python cli.py), __name__ is set to "__main__".
When you import the file as a module (e.g., import cli), __name__ is set to the module’s name (e.g., "cli").

✅ Why use this pattern?

Prevents code from running on import (important for tests and reuse).
Allows the file to act as both a script and a module.

✅ How it works in this project

In expenses/cli.py, the main() function handles argument parsing and runs the CLI.
The guard ensures main() runs only when executed as a script, not when imported.

✅ Running the CLI
From the project root:
```python -m expenses.cli add 12.5 groceries --note "milk"```
```python -m expenses.cli list```
```python -m expenses.cli summary```

When using -m, Python sets __name__ = "__main__" inside cli.py, so main() executes.

Improvemnets to be done next:
Reset the app when move away from tab
