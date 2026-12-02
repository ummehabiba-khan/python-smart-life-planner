from dataclasses import dataclass, field

@dataclass
class Budget:
    month: str
    budget_type: str
    available_amount: float
    planned: dict = field(default_factory=dict)
    expenses: list = field(default_factory=list)
