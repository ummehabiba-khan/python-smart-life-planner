from dataclasses import dataclass, asdict

@dataclass
class TripPlan:
    budget: float
    travellers: int
    destination: str
    departure_city: str
    days: int
    nights: int
    travel_category: str = "Standard"
    transportation: str = "Bus"
    accommodation: str = "Hotel"
    confirmed: bool = False
    costs: dict = None

    def to_dict(self):
        return asdict(self)
