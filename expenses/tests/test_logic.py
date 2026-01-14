import pytest
from datetime import date, datetime
from ..logic import add_expense, summary_by_category, list_expenses, archive_expenses, update_expense_logic, delete_expense_logic
#from ..storage import load_expenses


class FakeDateTime(datetime):
    """Subclass datetime.date to override today() for deterministic tests."""
    @classmethod
    def today(cls):
        return cls(2025, 12, 8)   # fixed test date

    @classmethod
    def now(cls, tz=None):
        # Explicit date + time
        dt = cls(2025, 12, 8, 15, 30, 45)
        return dt if tz is None else tz.fromutc(dt.replace(tzinfo=tz))
    



def test_add_expense_happy_path(tmp_path, monkeypatch):
    monkeypatch.setattr("expenses.storage.FILE", tmp_path / "expenses.csv")
    exp = add_expense(10.0, "transport", date(2025, 12, 1), "tram")
    data = list_expenses()
    assert len(data) == 1
    assert data[0]["amount"] == 10.0
    assert data[0]["category"] == "transport"

def test_add_expense_validation(monkeypatch, tmp_path):
    monkeypatch.setattr("expenses.storage.FILE", tmp_path / "expenses.csv")
    with pytest.raises(ValueError):
        add_expense(0, "food")
    with pytest.raises(ValueError):
        add_expense(5, "")

def test_summary_by_category(monkeypatch, tmp_path):
    monkeypatch.setattr("expenses.storage.FILE", tmp_path / "expenses.csv")
    add_expense(5, "food", date(2025, 12, 1))
    add_expense(10, "food", date(2025, 12, 2))
    add_expense(7, "travel", date(2025, 12, 2))
    s,t = summary_by_category()
    assert t == 22
    assert s["food"] == 15
    assert s["travel"] == 7


def test_archive_moves_file_to_temp_with_timestamp(tmp_path, monkeypatch):
    # Arrange: point the storage FILE to a temp file
    monkeypatch.setattr("expenses.storage.FILE", tmp_path / "expenses.csv")

    # Freeze date.today() used inside archive_expenses_file
    monkeypatch.setattr("expenses.storage.datetime", FakeDateTime, raising=True)

    # Add an expense
    add_expense(5, "food", date(2025, 12, 1))

    # Act
    dest = archive_expenses()
    # Assert: destination path and existence
    assert dest is not None
    assert dest.parent == tmp_path / "temp"
    assert dest.name == "expenses_2025-12-08_153045.csv"
    assert dest.exists()

    # Original file should no longer exist (it was moved)
    assert not (tmp_path / "expenses.csv").exists()

    # Optional: verify contents survived the move
    content = dest.read_text(encoding="utf-8")
    assert "5,food,2025-12-01" in content


def test_archive_expenses_file_raises_when_missing(tmp_path, monkeypatch):
    # Arrange: point the module's global FILE to a path that does not exist
    
    monkeypatch.setattr("expenses.storage.FILE",tmp_path / "expenses.csv")

    # Act + Assert: the function should raise FileNotFoundError
    with pytest.raises(FileNotFoundError) as excinfo:
        dest = archive_expenses()

    """# Optional: verify message includes the path
    assert str(missing) in str(excinfo.value)

    # And: ensure no 'temp' directory was created as a side effect
    assert not (missing.parent / "temp").exists()"""


        
def test_update_expense(tmp_path, monkeypatch):
    # Arrange: point the module's global FILE to a path that does not exist
    
    monkeypatch.setattr("expenses.storage.FILE",tmp_path / "expenses.csv")
    # Add an expense
    add_expense(5, "food", date(2025, 12, 1))
    update_expense_logic("food", date(2025, 12, 1), 15, "groceries", date(2025, 12, 2), "weekly shopping")
    data = list_expenses()
    assert len(data) == 1
    assert data[0]["amount"] == 15
    assert data[0]["category"] == "groceries"


def test_delete_expense(tmp_path, monkeypatch):
    # Arrange: point the module's global FILE to a temp path
    monkeypatch.setattr("expenses.storage.FILE", tmp_path / "expenses.csv")
    
    # Add multiple expenses
    add_expense(5, "food", date(2025, 12, 1))
    add_expense(10, "travel", date(2025, 12, 2))
    add_expense(7, "food", date(2025, 12, 3))
    
    # Verify we have 3 expenses
    data = list_expenses()
    assert len(data) == 3
    
    # Act: delete one expense
    result = delete_expense_logic("food", date(2025, 12, 1))
    
    # Assert: verify deletion and confirmation message
    assert "Deleted expense" in result
    data = list_expenses()
    assert len(data) == 2
    assert all(exp["category"] != "food" or exp["when"] != date(2025, 12, 1) for exp in data)


def test_delete_expense_not_found(tmp_path, monkeypatch):
    # Arrange: point the module's global FILE to a temp path
    monkeypatch.setattr("expenses.storage.FILE", tmp_path / "expenses.csv")
    
    # Add an expense
    add_expense(5, "food", date(2025, 12, 1))
    
    # Act & Assert: try to delete non-existent expense
    with pytest.raises(ValueError) as excinfo:
        delete_expense_logic("travel", date(2025, 12, 1))
    
    assert "not found" in str(excinfo.value)
    