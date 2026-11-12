# core/charging.py
"""
وحدة حساب زمن شحن السيارات في المحطات (Charging Operations Module).
"""

from typing import Any

def calculate_charging_time_minutes(
    current_battery_kwh: float,
    target_battery_kwh: float,
    station: Any,
    charging_efficiency: float = 0.90
) -> float:
    """
    تحسب الوقت المطلوب بالشحن بالدقائق للوصول من الطاقة الحالية إلى المستهدفة.
    
    الشروط:
    - target_battery_kwh لا تقل عن current_battery_kwh.
    - target_battery_kwh لا تتجاوز السعة الإجمالية للسيارة إن أمكن التحقق.
    - charging_efficiency بين 0 و 1.
    """
    if current_battery_kwh < 0 or target_battery_kwh < 0:
        raise ValueError("قيم شحن البطارية يجب أن تكون غير سالبة.")
        
    if target_battery_kwh < current_battery_kwh:
        raise ValueError("الطاقة المستهدفة للبطارية لا يمكن أن تكون أقل من الطاقة الحالية.")
        
    if station.charging_power_kw <= 0:
        raise ValueError("قدرة محطة الشحن يجب أن تكون أكبر من الصفر.")
        
    if not (0.0 < charging_efficiency <= 1.0):
        raise ValueError("كفاءة الشحن يجب أن تكون أكبر من 0 وأقل من أو تساوي 1.0.")

    energy_to_add = target_battery_kwh - current_battery_kwh
    if energy_to_add == 0:
        return 0.0
        
    effective_power_kw = station.charging_power_kw * charging_efficiency
    charging_time_hours = energy_to_add / effective_power_kw
    
    return charging_time_hours * 60.0