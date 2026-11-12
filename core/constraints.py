# core/constraints.py
"""
وحدة التحقق من القيود (Constraints Verification Module).
"""

from typing import List, Any
from core.battery import has_sufficient_battery

def check_vehicle_capacity(customers: List[Any], vehicle: Any) -> bool:
    """
    تتحقق مما إذا كان إجمالي طلبات العملاء أقل من أو يساوي حمولة السيارة القصوى.
    """
    total_demand = sum(customer.demand_kg for customer in customers)
    return total_demand <= vehicle.max_load_kg

def check_battery_for_leg(
    current_battery_kwh: float,
    distance_km: float,
    vehicle: Any,
    reserve_kwh: float = 0.0
) -> bool:
    """
    تحقق مباشر من إمكانية تنفيذ مرحلة واحدة (Leg) من المسار.
    """
    return has_sufficient_battery(current_battery_kwh, distance_km, vehicle, reserve_kwh)

def check_customer_time_window(arrival_time_minutes: float, customer: Any) -> bool:
    """
    تتحقق من عدم تجاوز وقت الوصول للموعد النهائي للعميل (due_time).
    الوصول المبكر (قبل ready_time) مسموح به مع الانتظار.
    """
    return arrival_time_minutes <= customer.due_time

def get_time_window_status(arrival_time_minutes: float, customer: Any) -> str:
    """
    تعيد حالة النظرة الزمنية لوصول السيارة:
    - 'early': وصلت السيارة قبل بداية الوقت المسموح (تتطلب انتظاراً).
    - 'on_time': وصلت السيارة داخل النافذة الزمنية المحددة.
    - 'late': وصلت السيارة بعد الموعد النهائي (انتهاك قيد زمنية).
    """
    if arrival_time_minutes < customer.ready_time:
        return 'early'
    elif customer.ready_time <= arrival_time_minutes <= customer.due_time:
        return 'on_time'
    else:
        return 'late'