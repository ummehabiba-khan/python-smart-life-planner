def money(value):
    return f"PKR {value:,.2f}"

def percentage(part, whole):
    return (part / whole * 100) if whole else 0.0
