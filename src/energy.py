"""
energy.py - Retrieves energy consumption statistics.

Note: The Polestar 3 is a fully electric vehicle.
      Energy consumption is measured in kWh/100 km.
"""

from pypolestar import PolestarApi


async def show_energy_consumption(api: PolestarApi) -> None:
    """Print average energy consumption from the current trip meter."""
    print("\n--- Energy Consumption ---")
    try:
        data = await api.get_odometer_data()
        if not data:
            print("No energy data available.")
            return

        avg_consumption = data.get("averageEnergyConsumptionKwhPer100Km", {}).get("value")
        avg_speed       = data.get("averageSpeedKmPerHour", {}).get("value")
        trip_km         = data.get("tripMeterAutomatic", {}).get("value")

        if avg_consumption is not None:
            print(f"  Avg consumption : {avg_consumption} kWh/100 km")
        if avg_speed is not None:
            print(f"  Avg speed       : {avg_speed} km/h")
        if trip_km is not None:
            print(f"  Trip distance   : {trip_km} km")

        if avg_consumption is not None and trip_km is not None:
            total_kwh = (avg_consumption * trip_km) / 100
            print(f"  Total used      : {total_kwh:.1f} kWh this trip")

    except Exception as e:
        print(f"  ERROR: {e}")
