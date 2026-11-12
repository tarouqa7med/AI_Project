# core/fitness.py
"""
وحدة تقييم جودة المسارات ودالة الصلاحية (Fitness Function Module).
"""

from typing import Dict, Optional

DEFAULT_SCALES: Dict[str, float] = {
    'distance': 10.0,         # 10 km
    'travel_time': 60.0,      # 60 minutes
    'energy': 10.0,           # 10 kWh
    'charging_time': 30.0     # 30 minutes
}

DEFAULT_WEIGHTS: Dict[str, float] = {
    'distance': 1.0,
    'travel_time': 1.0,
    'energy': 1.0,
    'charging_time': 1.0
}

def calculate_fitness(
    total_distance_km: float,
    total_travel_time_minutes: float,
    total_energy_kwh: float,
    total_charging_time_minutes: float,
    penalty: float = 0.0,
    weights: Optional[Dict[str, float]] = None,
    scales: Optional[Dict[str, float]] = None
) -> float:
    """
    تحسب قيمة Fitness الكلية للحل (كلما قلّت القيمة كان الحل أفضل).
    """
    if weights is None:
        weights = DEFAULT_WEIGHTS
    if scales is None:
        scales = DEFAULT_SCALES

    # التأكد من عدم القسمة على صفر في المقاييس
    norm_distance = total_distance_km / max(scales.get('distance', 10.0), 1e-6)
    norm_travel_time = total_travel_time_minutes / max(scales.get('travel_time', 60.0), 1e-6)
    norm_energy = total_energy_kwh / max(scales.get('energy', 10.0), 1e-6)
    norm_charging_time = total_charging_time_minutes / max(scales.get('charging_time', 30.0), 1e-6)

    weighted_cost = (
        weights.get('distance', 1.0) * norm_distance +
        weights.get('travel_time', 1.0) * norm_travel_time +
        weights.get('energy', 1.0) * norm_energy +
        weights.get('charging_time', 1.0) * norm_charging_time
    )

    return weighted_cost + max(0.0, penalty)