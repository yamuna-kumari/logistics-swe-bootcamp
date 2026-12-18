def normalize_text(value: str | None) -> str:
    """
    Clean a text value by trimming spaces and converting to lowercase.
    If value is None, return an empty string "".
    """
    # TODO 1: Handle None by returning ""
    if value is None:
        return ""

    # TODO 2: Return stripped, lowercased text
    return value.strip().lower()


def calculate_line_total(
    weight_kg: float,
    rate_per_kg: float,
    fuel_surcharge_pct: float,
) -> float:
    """
    Compute invoice line total = weight_kg * rate_per_kg * (1 + fuel_surcharge_pct / 100),
    rounded to 2 decimal places as a native Python float.

    Raise ValueError if weight_kg <= 0 or rate_per_kg <= 0.
    """
    # TODO 3: Raise ValueError if weight_kg <= 0 or rate_per_kg <= 0
    if weight_kg <= 0 or rate_per_kg <= 0:
        raise ValueError("weight cannot be negative")

    # TODO 4: Compute total with fuel surcharge and return round(float(total), 2)
    total = weight_kg * rate_per_kg * (1 + fuel_surcharge_pct / 100)
    return round(float(total), 2)
