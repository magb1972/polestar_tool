"""
menu.py - Interactive CLI menu for the Polestar tool.
"""

from pypolestar import PolestarApi
from location import show_location
from vehicle_data import show_battery_status, show_odometer
from energy import show_energy_consumption


async def main_menu(api: PolestarApi) -> None:
    """Display and handle the main interactive menu."""
    while True:
        print("\n========== Polestar 3 Tool ==========")
        print("  1. Battery & range")
        print("  2. Location")
        print("  3. Odometer")
        print("  4. Energy consumption")
        print("  5. All data")
        print("  0. Exit")
        print("=====================================")

        choice = input("Select option: ").strip()

        if choice == "1":
            await show_battery_status(api)
        elif choice == "2":
            await show_location(api)
        elif choice == "3":
            await show_odometer(api)
        elif choice == "4":
            await show_energy_consumption(api)
        elif choice == "5":
            await show_battery_status(api)
            await show_location(api)
            await show_odometer(api)
            await show_energy_consumption(api)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid option, try again.")
