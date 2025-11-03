# Weather Severity Project

total_rain = 0.0
total_wind = 0.0
count = 0

while True:
    # Read one line of input
    data = input().strip()

    # Skip empty lines (if any)
    if data == "":
        continue

    # Split input into parts
    parts = data.split()

    # First value is rain
    rain = float(parts[0])

    # Sentinel check: stop when rain is -1.0
    if rain == -1.0:
        break

    # Second value is wind
    wind = float(parts[1])

    # Accumulate totals
    total_rain += rain
    total_wind += wind
    count += 1

# Avoid division by zero
if count > 0:
    avg_rain = total_rain / count
    avg_wind = total_wind / count
    severity = (avg_rain * 10) + avg_wind

    # Output results
    print(f"The average rain is {avg_rain:.1f} inches")
    print(f"The average wind is {avg_wind:.1f} mph")
    print(f"The weather severity for these {count} readings is: {severity:.1f}")
else:
    print("No data entered.")