from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Expense:
    amount: float
    category: str
    when: date
    note: Optional[str] = None
