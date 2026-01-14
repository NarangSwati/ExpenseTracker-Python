
from datetime import date
from collections import defaultdict
from .models import Expense
from .storage import save_expense, load_expenses, archive_expenses_file, update_expense, delete_expense


def add_expense(amount: float, category: str, when: date | None = None, note: str | None = None):
    when = when or date.today()
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if not category:
        raise ValueError("Category is required.")

    exp = Expense(amount=amount, category=category.lower(), when=when, note=note)
    save_expense(exp)
    return exp


def list_expenses(start: date | None = None, end: date | None = None):
    items = load_expenses()
    if start or end:
        def in_range(d: date) -> bool:
            return (not start or d >= start) and (not end or d <= end)

        items = [i for i in items if in_range(i["when"])]
    return items


def summary_by_category(start: date | None = None, end: date | None = None):
    items = list_expenses(start, end)
    totals = defaultdict(float)

    for i in items:
        totals[i["category"]] += i["amount"]
    total = sum(totals.values())
    return totals, total

def archive_expenses():
    dest = archive_expenses_file()
    return dest


def update_expense_logic(lookup_category: str , lookup_date: date, amount: float, category: str, when: date | None = None, note: str | None = None):
   
    if amount <= 0:
        raise ValueError("Amount must be positive.")

    updated_exp = Expense(amount=amount, category=category.lower(), when=when, note=note)
    
    # Call storage update function
    update_expense(lookup_category.lower(), lookup_date, updated_exp)
    return updated_exp


def delete_expense_logic(category: str, when: date):
    """Delete an expense matching the given category and date."""
    delete_expense(category.lower(), when)
    return f"Deleted expense: category={category}, date={when}"