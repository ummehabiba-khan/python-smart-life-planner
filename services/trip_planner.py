
from models.destination import Destination
from models.trip import TripPlan
from utils.validators import validate_trip_inputs
from services.trip_calculator import TripCostCalculator
from services.feasibility_checker import TripFeasibilityChecker


class TripPlanner:
    def __init__(self, data_manager):
        self.dm = data_manager
        self.destinations = {
            d["name"].lower(): Destination.from_dict(d)
            for d in self.dm.load_json("data/destinations.json", [])
        }
        self.calculator = TripCostCalculator()
        self.checker = TripFeasibilityChecker()

    def destination(self, name):
        try:
            return self.destinations[name.strip().lower()]
        except (KeyError, AttributeError):
            raise ValueError(
                "Unknown destination. Please choose a destination from the list."
            )

    def create_plan(
        self, budget, travellers, destination, departure_city,
        days, nights, travel_category="Standard",
        transportation="Bus", accommodation="Hotel"
    ):
        budget, travellers, days, nights = validate_trip_inputs(
            budget, travellers, days, nights
        )

        dest = self.destination(destination)

        if travel_category not in dest.travel_categories:
            raise ValueError(
                f"{travel_category} travel category is not available for {dest.name}."
            )

        if transportation not in dest.transport_options:
            raise ValueError(
                f"{transportation} transportation is not available for {dest.name}."
            )

        if accommodation not in dest.accommodation_options:
            raise ValueError(
                f"{accommodation} is not available for {dest.name}."
            )

        plan = TripPlan(
            budget, travellers, dest.name, departure_city,
            days, nights, travel_category, transportation, accommodation
        )

        self.recalculate(plan)
        return plan

    def recalculate(self, plan):
        dest = self.destination(plan.destination)

        factors = {
            "Budget": 0.85,
            "Standard": 1.0,
            "Premium": 1.6
        }

        transport_factor = factors.get(plan.travel_category, 1.0)
        accommodation_factor = factors.get(plan.travel_category, 1.0)

        plan.costs = self.calculator.calculate(
            dest,
            plan.travellers,
            plan.days,
            plan.nights,
            transport_factor,
            accommodation_factor
        )

        plan.feasibility = self.checker.check(
            plan.costs["total"],
            plan.budget
        )

        return plan

    def save_confirmed(self, plan):
        if not plan.confirmed:
            raise ValueError("Only a confirmed trip can be saved.")

        records = self.dm.load_json("data/trips.json", [])
        records.append(plan.to_dict())
        self.dm.save_json("data/trips.json", records)

    def itinerary(self, plan):
        lines = [
            f"Day 1: Depart from {plan.departure_city}, travel to {plan.destination}, and explore locally."
        ]

        for day in range(2, plan.days + 1):
            if day == plan.days:
                lines.append(
                    f"Day {day}: Breakfast, final sightseeing, and return journey to {plan.departure_city}."
                )
            else:
                lines.append(
                    f"Day {day}: Breakfast, sightseeing, local activities, and overnight stay."
                )

        if plan.days == 1:
            lines[0] = (
                f"Day 1: Depart from {plan.departure_city}, visit {plan.destination}, and return the same day."
            )

        return lines
