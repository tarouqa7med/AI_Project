from dataclasses import dataclass


@dataclass
class Customer:
    """A delivery customer located on the city grid."""

    customer_id: str
    x: float
    y: float
    demand_kg: float
    ready_time: int       # Minutes after midnight
    due_time: int         # Minutes after midnight
    service_minutes: int  # Time needed to complete the delivery


CUSTOMERS = [
    Customer("C1", 5, 3, 25, 8 * 60, 10 * 60, 10),
    Customer("C2", 2, 7, 40, 9 * 60, 12 * 60, 12),
    Customer("C3", 8, 6, 30, 8 * 60, 11 * 60, 10),
    Customer("C4", 10, 2, 20, 10 * 60, 13 * 60, 8),
    Customer("C5", 4, 10, 35, 9 * 60, 12 * 60, 12),
    Customer("C6", 12, 8, 45, 11 * 60, 14 * 60, 15),
    Customer("C7", 7, 12, 15, 8 * 60, 11 * 60, 8),
    Customer("C8", 1, 3, 30, 10 * 60, 13 * 60, 10),
    Customer("C9", 13, 4, 25, 12 * 60, 15 * 60, 10),
    Customer("C10", 9, 10, 20, 9 * 60, 12 * 60, 8),
]
