
import csv
from pathlib import Path
from datetime import date, datetime

#FILE = Path("expenses.csv")
FILE = Path.cwd() / "expenses.csv"

def init_storage():
    if not FILE.exists():
        with FILE.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["amount", "category", "when", "note"])


def save_expense(expense):
    init_storage()  # ensure header exists before appending
    with FILE.open("a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            expense.amount,
            expense.category,
            expense.when.isoformat(),
            expense.note or ""
        ])


def load_expenses():
    init_storage()
    rows = []
    with FILE.open("r", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "amount": float(r["amount"]),
                "category": r["category"],
                "when": date.fromisoformat(r["when"]),
                "note": r["note"] or None
            })
    return rows

def update_expense(category: str, when: date, updated_expense):
    """Update an expense matching the given category and date with the updated expense object."""
    if not FILE.exists():
        raise FileNotFoundError(f"Expenses file not found: {FILE}")
    
    rows = []
    updated = False
    
    with FILE.open("r", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["category"] == category and date.fromisoformat(r["when"]) == when:
                # Replace with updated expense
                rows.append({
                    "amount": updated_expense.amount,
                    "category": updated_expense.category,
                    "when": updated_expense.when.isoformat(),
                    "note": updated_expense.note or ""
                })
                updated = True
            else:
                rows.append(r)
    
    if not updated:
        raise ValueError(f"Expense with category '{category}' and date '{when}' not found")
    
    # Write updated rows back to file
    with FILE.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["amount", "category", "when", "note"])
        writer.writeheader()
        writer.writerows(rows)


def delete_expense(category: str, when: date):
    """Delete an expense matching the given category and date."""
    if not FILE.exists():
        raise FileNotFoundError(f"Expenses file not found: {FILE}")
    
    rows = []
    deleted = False
    
    with FILE.open("r", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["category"] == category and date.fromisoformat(r["when"]) == when:
                # Skip this row (delete it)
                deleted = True
            else:
                rows.append(r)
    
    if not deleted:
        raise ValueError(f"Expense with category '{category}' and date '{when}' not found")
    
    # Write remaining rows back to file
    with FILE.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["amount", "category", "when", "note"])
        writer.writeheader()
        writer.writerows(rows)


def archive_expenses_file() -> Path:
    
    if not FILE.exists():
        # Explicit and descriptive exception for callers
        raise FileNotFoundError(f"Expenses file not found: {FILE}")

    """Move current expenses file to an archive with a timestamp."""
    temp_dir = FILE.parent / "temp"
    temp_dir.mkdir(exist_ok=True)
    archive_name = f"expenses_{datetime.now().strftime('%Y-%m-%d_%H%M%S')}.csv"
    dest = temp_dir / archive_name
    FILE.rename(dest)
    return dest
