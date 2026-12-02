class TripFeasibilityChecker:
    def check(self, total, budget):
        if total < budget:
            return {"status": "Within Budget", "balance": round(budget-total, 2), "shortage": 0}
        if total == budget:
            return {"status": "Exactly Within Budget", "balance": 0, "shortage": 0}
        return {"status": "Over Budget", "balance": 0, "shortage": round(total-budget, 2)}
