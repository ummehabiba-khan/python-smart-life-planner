import math

class TripCostCalculator:
    EMERGENCY_RATE = 0.10

    def calculate(self, destination, travellers, days, nights, transport_factor=1.0, accommodation_factor=1.0):
        rooms = math.ceil(travellers / destination.room_capacity)
        transport = destination.transport_per_person * travellers * transport_factor
        accommodation = destination.room_per_night * rooms * nights * accommodation_factor
        food = destination.food_per_person_day * travellers * days
        activities = destination.activities_misc_per_person * travellers
        subtotal = transport + accommodation + food + activities
        emergency = subtotal * self.EMERGENCY_RATE
        total = subtotal + emergency
        return {
            "transportation": round(transport, 2), "rooms": rooms,
            "accommodation": round(accommodation, 2), "food": round(food, 2),
            "activities_misc": round(activities, 2), "emergency": round(emergency, 2),
            "subtotal": round(subtotal, 2), "total": round(total, 2),
            "per_person": round(total / travellers, 2)
        }
