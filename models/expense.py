from dataclasses import dataclass
from datetime import date
import uuid

@dataclass
class Expense:
    category: str
    amount: float
    description: str
    expense_date: str
    expense_id: str = ""

    def __post_init__(self):
        if not self.expense_id:
            self.expense_id = str(uuid.uuid4())[:8]
        if self.amount < 0:
            raise ValueError("Expense amount cannot be negative.")
