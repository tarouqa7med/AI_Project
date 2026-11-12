from dataclasses import dataclass

from data.customers import CUSTOMERS
from data.stations import STATIONS
from data.vehicles import VEHICLES


@dataclass
class Depot:
    depot_id: str
    x: float
    y: float


class City:
    """Combines the depot, customers, charging stations, and vehicles."""

    def __init__(self, depot, customers, stations, vehicles):
        self.depot = depot
        self.customers = customers
        self.stations = stations
        self.vehicles = vehicles

    def print_summary(self):
        print("\n========== EV FLEET CITY ==========")
        print(f"Depot: {self.depot.depot_id} at ({self.depot.x}, {self.depot.y})")
        print(f"Customers: {len(self.customers)}")
        print(f"Charging stations: {len(self.stations)}")
        print(f"Vehicles: {len(self.vehicles)}")

        print("\n--- Customers ---")
        for customer in self.customers:
            print(
                f"{customer.customer_id}: position=({customer.x}, {customer.y}), "
                f"load={customer.demand_kg} kg, "
                f"time window={customer.ready_time}-{customer.due_time} minutes"
            )

        print("\n--- Charging Stations ---")
        for station in self.stations:
            print(
                f"{station.station_id}: position=({station.x}, {station.y}), "
                f"power={station.charging_power_kw} kW"
            )

        print("\n--- Vehicles ---")
        for vehicle in self.vehicles:
            print(
                f"{vehicle.vehicle_id}: effective battery="
                f"{vehicle.effective_battery_capacity_kwh:.1f} kWh, "
                f"initial battery={vehicle.initial_battery_kwh} kWh, "
                f"max load={vehicle.max_load_kg} kg, "
                f"consumption={vehicle.consumption_kwh_per_km} kWh/km"
            )


def create_sample_city():
    """Build the first sample city used for development and testing."""
    depot = Depot("DEPOT", 0, 0)
    return City(depot, CUSTOMERS, STATIONS, VEHICLES)
