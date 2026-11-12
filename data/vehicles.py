from dataclasses import dataclass


@dataclass
class Vehicle:
    """An electric delivery vehicle."""

    vehicle_id: str
    battery_capacity_kwh: float
    initial_battery_kwh: float
    max_load_kg: float
    consumption_kwh_per_km: float
    battery_health: float
    degradation_rate_per_cycle: float

    @property
    def effective_battery_capacity_kwh(self):
        """Battery capacity after accounting for battery health."""
        return self.battery_capacity_kwh * self.battery_health


VEHICLES = [
    Vehicle("V1", 60, 60, 250, 0.20, 1.00, 0.0002),
    Vehicle("V2", 75, 73.5, 300, 0.23, 0.98, 0.0002),
]
