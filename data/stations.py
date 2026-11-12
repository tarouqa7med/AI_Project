from dataclasses import dataclass


@dataclass
class ChargingStation:
    """A charging station with a charging power rating."""

    station_id: str
    x: float
    y: float
    charging_power_kw: float


STATIONS = [
    ChargingStation("S1", 6, 5, 50),
    ChargingStation("S2", 11, 9, 100),
]
