from dataclasses import dataclass

@dataclass
class Destination:
    name: str
    region: str
    category: str
    transport_per_person: float
    room_per_night: float
    food_per_person_day: float
    activities_misc_per_person: float
    room_capacity: int
    travel_categories: list
    transport_options: list
    accommodation_options: list

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
