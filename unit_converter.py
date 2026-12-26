"""Length, mass, temperature and time conversions."""

# Factors convert each unit into the category's base unit.
UNIT_FACTORS = {
    "length": {
        "m": 1.0, "km": 1000.0, "cm": 0.01, "mm": 0.001,
        "mi": 1609.344, "ft": 0.3048, "in": 0.0254,
    },
    "weight": {
        "kg": 1.0, "g": 0.001, "mg": 0.000001,
        "lb": 0.45359237, "oz": 0.028349523125,
    },
    "time": {
        "s": 1.0, "min": 60.0, "hr": 3600.0, "day": 86400.0,
    },
}


def convert_units(value, category, from_unit, to_unit):
    category = category.lower().strip()
    from_unit = from_unit.lower().strip()
    to_unit = to_unit.lower().strip()

    if category == "temperature":
        return convert_temperature(value, from_unit, to_unit)
    if category not in UNIT_FACTORS:
        raise ValueError("Choose length, weight, time, or temperature.")
    units = UNIT_FACTORS[category]
    if from_unit not in units or to_unit not in units:
        raise ValueError(f"Unsupported unit. Available units: {', '.join(units)}")
    return value * units[from_unit] / units[to_unit]


def convert_temperature(value, from_unit, to_unit):
    supported = {"c", "f", "k"}
    if from_unit not in supported or to_unit not in supported:
        raise ValueError("Temperature units must be c, f, or k.")
    # Convert input to Celsius first.
    if from_unit == "c":
        celsius = value
    elif from_unit == "f":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if to_unit == "c":
        return celsius
    if to_unit == "f":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def run_unit_converter():
    print("\n--- Unit Converter ---")
    print("Categories: length, weight, temperature, time")
    print("Length units: m, km, cm, mm, mi, ft, in")
    print("Weight units: kg, g, mg, lb, oz")
    print("Temperature units: c, f, k")
    print("Time units: s, min, hr, day")
    try:
        category = input("Category: ").strip().lower()
        value = float(input("Value: "))
        source = input("From unit: ").strip().lower()
        target = input("To unit: ").strip().lower()
        result = convert_units(value, category, source, target)
        print(f"Result: {value:g} {source} = {result:.6g} {target}")
    except ValueError as error:
        print(f"Conversion error: {error}")
