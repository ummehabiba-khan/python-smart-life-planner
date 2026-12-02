from dataclasses import replace

class TripOptimizer:
    def __init__(self, planner):
        self.planner = planner

    def affordable_destinations(self, plan):
        options = []
        for dest in self.planner.destinations.values():
            candidate = replace(plan, destination=dest.name)
            if candidate.transportation not in dest.transport_options:
                candidate.transportation = dest.transport_options[0]
            if candidate.accommodation not in dest.accommodation_options:
                candidate.accommodation = dest.accommodation_options[0]
            if candidate.travel_category not in dest.travel_categories:
                candidate.travel_category = "Standard"
            self.planner.recalculate(candidate)
            if candidate.costs["total"] <= candidate.budget:
                options.append(candidate)
        return sorted(options, key=lambda p: (p.destination.lower() != plan.destination.lower(),
                                               p.costs["total"], -p.days, -p.travellers))

    def max_affordable_travellers(self, plan):
        low, high, best = 0, 100, 0
        while low <= high:
            mid = (low + high) // 2
            if mid == 0:
                low = 1
                continue
            candidate = replace(plan, travellers=mid)
            self.planner.recalculate(candidate)
            if candidate.costs["total"] <= candidate.budget:
                best, low = mid, mid + 1
            else:
                high = mid - 1
        return best

    def minimum_budget(self, plan):
        return self.planner.recalculate(replace(plan)).costs["total"]

    def shorter_duration(self, plan):
        candidates = []
        for days in range(1, plan.days + 1):
            for nights in range(min(days, plan.nights), -1, -1):
                candidate = replace(plan, days=days, nights=nights)
                self.planner.recalculate(candidate)
                if candidate.costs["total"] <= candidate.budget:
                    candidates.append(candidate)
        return max(candidates, key=lambda p: (p.days, p.nights)) if candidates else None
