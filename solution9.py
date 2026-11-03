def electricity_bill(kwh):
    if kwh < 0:
        return None

    tier1 = min(kwh, 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)

    energy_cost = tier1 * 480 + tier2 * 610 + tier3 * 730
    subtotal = energy_cost + 2000
    return round(subtotal * 1.10)


for usage in (0, 35, 50, 120, 200, 350):
    bill = electricity_bill(usage)
    usd = bill / 4100
    print(f"{usage:7} kWh -> {bill:9,} riel    (≈ {usd:7.2f} USD)")

try:
    monthly_usage = float(input("Enter monthly electricity consumption (kWh): "))
    monthly_bill = electricity_bill(monthly_usage)
    if monthly_bill is None:
        print("Consumption cannot be negative.")
    else:
        print(f"Your bill: {monthly_bill:,} riel (≈ {monthly_bill / 4100:.2f} USD)")
except (ValueError, EOFError):
    print("Please enter a valid consumption value.")
