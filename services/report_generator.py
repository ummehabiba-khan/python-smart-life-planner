from datetime import datetime
import uuid

class ReportGenerator:
    def trip_summary(self, plan):
        if not plan.confirmed:
            raise ValueError("Confirm the trip before generating a report.")
        return {"report_id": str(uuid.uuid4())[:12], "generated": datetime.now().isoformat(timespec="seconds"),
                "destination": plan.destination, "costs": plan.costs, "feasibility": plan.feasibility,
                "itinerary": plan.itinerary if hasattr(plan, "itinerary") else []}

    def budget_summary(self, budget, manager):
        return {"report_id": str(uuid.uuid4())[:12], "generated": datetime.now().isoformat(timespec="seconds"),
                "month": budget.month, "budget_type": budget.budget_type,
                "available_amount": budget.available_amount, **manager.summary(budget)}
