from collections import Counter, defaultdict, deque
from models.budget import Budget
from models.expense import Expense
from utils.validators import positive_number
from utils.calculations import percentage

HOME = ["Grocery","Electricity","Gas","Water","Internet","Rent","Kitchen supplies","Medical expenses","Transportation","Emergency savings","Other"]
PERSONAL = ["Cosmetics and personal care","Fitness and gym","Health and medical","Shopping","Clothing","Food and restaurants","Transportation","Education","Entertainment","Investments and savings","Other"]

class MonthlyBudgetManager:
    def __init__(self, data_manager):
        self.dm = data_manager
        self.history = deque(maxlen=20)

    def create_budget(self, month, budget_type, available_amount):
        amount = positive_number(available_amount, "Monthly budget")
        if budget_type not in ("Home & Kitchen", "Personal Finance"):
            raise ValueError("Choose Home & Kitchen or Personal Finance.")
        categories = HOME if budget_type == "Home & Kitchen" else PERSONAL
        return Budget(month, budget_type, amount, {c: 0.0 for c in categories}, [])

    def add_category(self, budget, category, planned=0):
        category = str(category).strip()
        if not category:
            raise ValueError("Category cannot be empty.")
        if category.lower() in {c.lower() for c in budget.planned}:
            raise ValueError("Category already exists.")
        budget.planned[category] = positive_number(planned, "Planned amount", allow_zero=True)

    def set_planned(self, budget, category, amount):
        if category not in budget.planned:
            raise ValueError("Category does not exist.")
        budget.planned[category] = positive_number(amount, "Planned amount", allow_zero=True)

    def add_expense(self, budget, category, amount, description, expense_date, expense_id=None):
        if category not in budget.planned:
            raise ValueError("Create the category before recording an expense.")
        expense = Expense(category, positive_number(amount, "Expense", allow_zero=True),
                          str(description), str(expense_date), expense_id or "")
        if any(e["expense_id"] == expense.expense_id for e in budget.expenses):
            raise ValueError("Duplicate expense ID.")
        budget.expenses.append(expense.__dict__)
        self.history.append(f"Added {expense.expense_id}")
        return expense.expense_id

    def update_expense(self, budget, expense_id, **changes):
        for item in budget.expenses:
            if item["expense_id"] == expense_id:
                if "amount" in changes:
                    item["amount"] = positive_number(changes["amount"], "Expense", allow_zero=True)
                for key in ("category", "description", "expense_date"):
                    if key in changes:
                        item[key] = changes[key]
                if item["category"] not in budget.planned:
                    raise ValueError("Expense category does not exist.")
                return
        raise ValueError("Expense ID not found.")

    def delete_expense(self, budget, expense_id):
        before = len(budget.expenses)
        budget.expenses = [e for e in budget.expenses if e["expense_id"] != expense_id]
        if len(budget.expenses) == before:
            raise ValueError("Expense ID not found.")

    def summary(self, budget):
        grouped = defaultdict(list)
        for expense in budget.expenses:
            grouped[expense["category"]].append(expense)
        actual = {category: sum(e["amount"] for e in grouped[category]) for category in budget.planned}
        planned_total = sum(budget.planned.values())
        actual_total = sum(actual.values())
        category_totals = Counter({k: v for k, v in actual.items()})
        return {
            "planned_by_category": dict(budget.planned), "actual_by_category": actual,
            "planned_total": planned_total, "actual_total": actual_total,
            "remaining_balance": budget.available_amount - actual_total,
            "savings": max(0, budget.available_amount - actual_total),
            "savings_percentage": percentage(max(0, budget.available_amount-actual_total), budget.available_amount),
            "overspending_categories": [c for c in actual if actual[c] > budget.planned[c]],
            "overall_overspending": actual_total > budget.available_amount,
            "unallocated": max(0, budget.available_amount - planned_total),
            "category_counter": dict(category_totals)
        }

    def save(self, budget):
        records = self.dm.load_json("data/budgets.json", [])
        records.append({"month":budget.month,"budget_type":budget.budget_type,
                        "available_amount":budget.available_amount,"planned":budget.planned,
                        "expenses":budget.expenses})
        self.dm.save_json("data/budgets.json", records)

    def load_all(self):
        return self.dm.load_json("data/budgets.json", [])
