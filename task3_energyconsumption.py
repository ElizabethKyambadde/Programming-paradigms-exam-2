

from functools import reduce

# Simulate sensor data
sensor_data = [
    {"location": "Downtown", "energy_usage_kWh": 1200, "time_of_day": "Night"},
    {"location": "Suburb", "energy_usage_kWh": 800, "time_of_day": "Evening"},
    {"location": "Industrial Area", "energy_usage_kWh": 1500, "time_of_day": "Day"},
    {"location": "Park", "energy_usage_kWh": 300, "time_of_day": "Afternoon"}
]

print("=" * 60)
print("SMART CITY ENERGY CONSUMPTION ANALYSIS")
print("=" * 60)
print("\nOriginal Sensor Data:")
for data in sensor_data:
    print(f"  {data['location']}: {data['energy_usage_kWh']} kWh at {data['time_of_day']}")

# Step 1: Normalize energy usage values (scale between 0 and 1)
print("\n" + "-" * 60)
print("Step 1: Normalizing Energy Usage Values")
print("-" * 60)

# Find min and max values for normalization
energy_values = list(map(lambda x: x['energy_usage_kWh'], sensor_data))
min_energy = min(energy_values)
max_energy = max(energy_values)

print(f"Min Energy: {min_energy} kWh, Max Energy: {max_energy} kWh")

# Normalize using map()
def normalize_data(data_point):
    """Normalize energy usage to 0-1 scale"""
    normalized_value = (data_point['energy_usage_kWh'] - min_energy) / (max_energy - min_energy)
    return {
        **data_point,
        'normalized_energy': round(normalized_value, 2)
    }

normalized_data = list(map(normalize_data, sensor_data))

print("\nNormalized Data:")
for data in normalized_data:
    print(f"  {data['location']}: {data['normalized_energy']} (original: {data['energy_usage_kWh']} kWh)")

# Step 2: Identify locations with high energy consumption (above threshold)
print("\n" + "-" * 60)
print("Step 2: Identifying High Energy Consumption Locations")
print("-" * 60)

# Define threshold (e.g., above 1000 kWh is considered high)
THRESHOLD = 1000
print(f"Threshold for high consumption: {THRESHOLD} kWh")

# Filter high consumption locations using filter()
high_consumption_locations = list(filter(
    lambda x: x['energy_usage_kWh'] > THRESHOLD,
    sensor_data
))

high_consumption_names = list(map(lambda x: x['location'], high_consumption_locations))

print(f"\nLocations with high energy consumption: {high_consumption_names}")
print("\nDetails:")
for loc in high_consumption_locations:
    print(f"  - {loc['location']}: {loc['energy_usage_kWh']} kWh")

# Step 3: Compute average energy usage using reduce()
print("\n" + "-" * 60)
print("Step 3: Computing Average Energy Usage")
print("-" * 60)

# Calculate total using reduce()
total_energy = reduce(
    lambda acc, x: acc + x['energy_usage_kWh'],
    sensor_data,
    0
)

average_energy = total_energy / len(sensor_data)

print(f"Total Energy Consumption: {total_energy} kWh")
print(f"Number of Locations: {len(sensor_data)}")
print(f"Average Energy Usage: {average_energy} kWh")

# Final Output Summary
print("\n" + "=" * 60)
print("FINAL INSIGHTS")
print("=" * 60)
print(f"• Locations with high energy consumption: {high_consumption_names}")
print(f"• Average energy usage: {int(average_energy)} kWh")
print("=" * 60)