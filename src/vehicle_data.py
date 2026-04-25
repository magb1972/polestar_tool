"""
vehicle_data.py - Retrieves battery, range, charging, and odometer data.
"""

from pypolestar import PolestarApi


async def show_battery_status(api: PolestarApi) -> None:
    """Print battery level, estimated range, and charging state."""
    print("\n--- Battery & Range ---")
    try:
        data = await api.get_ev_data()
        if not data:
            print("No battery data available.")
            return

        battery_pct = data.get("batteryChargeLevel", {}).get("value")
        est_range   = data.get("estimatedChargingTime", {})
        range_km    = data.get("estimatedRangeFull", {}).get("value")
        is_charging = data.get("chargingStatus", {}).get("value")

        print(f"  Battery level : {battery_pct}%")
        print(f"  Estimated range : {range_km} km")
        print(f"  Charging status : {is_charging}")

    except Exception as e:
        print(f"  ERROR: {e}")


async def show_odometer(api: PolestarApi) -> None:
    """Print current odometer reading."""
    print("\n--- Odometer ---")
    try:
        data = await api.get_odometer_data()
        if not data:
            print("No odometer data available.")
            return

        odometer = data.get("odometer", {}).get("value")
        trip     = data.get("tripMeterAutomatic", {}).get("value")

        print(f"  Total distance : {odometer} km")
        print(f"  Trip meter     : {trip} km")

    except Exception as e:
        print(f"  ERROR: {e}")
