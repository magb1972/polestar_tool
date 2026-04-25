"""
location.py - Retrieves and displays the vehicle's GPS position.
"""

from pypolestar import PolestarApi


async def show_location(api: PolestarApi) -> None:
    """Print the vehicle's current GPS coordinates and heading."""
    print("\n--- Location ---")
    try:
        data = await api.get_location()
        if not data:
            print("No location data available.")
            return

        lat       = data.get("latitude")
        lon       = data.get("longitude")
        heading   = data.get("heading")
        timestamp = data.get("timestamp")

        print(f"  Latitude  : {lat}")
        print(f"  Longitude : {lon}")
        if heading is not None:
            print(f"  Heading   : {heading} deg")
        if timestamp:
            print(f"  Timestamp : {timestamp}")
        print(f"\n  Maps link : https://maps.google.com/?q={lat},{lon}")

    except Exception as e:
        print(f"  ERROR: {e}")
