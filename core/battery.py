# core/battery.py
"""
وحدة حساب واستهلاك طاقة البطارية (Battery Management Module).
"""

from typing import Any

def calculate_energy_consumption(distance_km: float, vehicle: Any) -> float:
    """
    تحسب كمية الطاقة المستهلكة بالكيلووات/ساعة (kWh) لقطع مسافة محددة.
    """
    if distance_km < 0:
        raise ValueError("المسافة لا يمكن أن تكون بالسالب.")
    return distance_km * vehicle.consumption_kwh_per_km

def has_sufficient_battery(
    current_battery_kwh: float,
    distance_km: float,
    vehicle: Any,
    reserve_kwh: float = 0.0
) -> bool:
    """
    تتحقق مما إذا كانت الطاقة المتبقية في البطارية تكفي لقطع المسافة المطلوبة
    مع مراعاة الاحتفاظ باحتياطي أمان (reserve_kwh).
    """
    energy_needed = calculate_energy_consumption(distance_km, vehicle)
    available_energy = current_battery_kwh - reserve_kwh
    return available_energy >= energy_needed

def consume_battery(
    current_battery_kwh: float,
    distance_km: float,
    vehicle: Any
) -> float:
    """
    تحسب الطاقة المتبقية في البطارية بعد قطع مسافة معينة.
    ترفع ValueError إذا كانت الطاقة غير كافية.
    """
    energy_needed = calculate_energy_consumption(distance_km, vehicle)
    remaining_battery = current_battery_kwh - energy_needed
    
    # السماح بخطأ تقريب صغيراً جداً بدلاً من رفع استثناء بسبب الفواصل العشرية
    if remaining_battery < -1e-6:
        raise ValueError(
            f"طاقة البطارية الحالية ({current_battery_kwh:.2f} kWh) غير كافية لقطع "
            f"مسافة {distance_km:.2f} km والتي تطلب {energy_needed:.2f} kWh."
        )
    return max(0.0, remaining_battery)