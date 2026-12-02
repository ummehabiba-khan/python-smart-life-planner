import re

MAX_TRAVELLERS = 100
MAX_DAYS = 60

def positive_number(value, label="Amount", allow_zero=False):
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{label} must be a number.")
    if number < 0 or (number == 0 and not allow_zero):
        raise ValueError(f"{label} must be {'zero or greater' if allow_zero else 'greater than zero'}.")
    return number

def positive_int(value, label, maximum=None, allow_zero=False):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{label} must be a whole number.")
    if number < 0 or (number == 0 and not allow_zero):
        raise ValueError(f"{label} must be {'zero or greater' if allow_zero else 'greater than zero'}.")
    if maximum is not None and number > maximum:
        raise ValueError(f"{label} cannot exceed {maximum}.")
    return number

def validate_trip_inputs(budget, travellers, days, nights):
    budget = positive_number(budget, "Budget")
    travellers = positive_int(travellers, "Travellers", MAX_TRAVELLERS)
    days = positive_int(days, "Days", MAX_DAYS)
    nights = positive_int(nights, "Nights", MAX_DAYS, allow_zero=True)
    if nights > days:
        raise ValueError("Nights cannot be greater than days.")
    return budget, travellers, days, nights

def valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", str(email or "")))
