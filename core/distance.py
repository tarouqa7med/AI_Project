# core/distance.py
"""
وحدة حساب المسافات في شبكة المدينة (Distance Metrics Module).
تتعامل مع النقاط المختلفة مثل Depot و Customer و ChargingStation أو الأزواج (x, y).
"""

import math
from typing import Any, List, Union, Tuple

PointType = Union[Any, Tuple[float, float], List[float]]

def _extract_coordinates(point: PointType) -> Tuple[float, float]:
    """
    دالة مساعدة لاستخراج الإحداثيات (x, y) من أي كائن أو tuple.
    """
    if hasattr(point, 'x') and hasattr(point, 'y'):
        return float(point.x), float(point.y)
    elif isinstance(point, (tuple, list)) and len(point) >= 2:
        return float(point[0]), float(point[1])
    else:
        raise TypeError(f"تعذر استخراج الإحداثيات من الكائن: {type(point)}")

def calculate_distance(point_a: PointType, point_b: PointType) -> float:
    """
    تحسب المسافة الإقليدية المستقيمة بين نقطتين على المستوى ثنائي الأبعاد.
    
    المعادلة: sqrt((x2 - x1)^2 + (y2 - y1)^2)
    الوحدة الإفتراضية: كيلو متر (km).
    """
    x1, y1 = _extract_coordinates(point_a)
    x2, y2 = _extract_coordinates(point_b)
    
    return math.hypot(x2 - x1, y2 - y1)

def calculate_route_distance(points: List[PointType]) -> float:
    """
    تحسب المسافة الكلية لمسار كامل يتكون من سلسلة متتابعة من النقاط.
    مثال: [Depot -> C1 -> C2 -> Depot]
    """
    if len(points) < 2:
        return 0.0
    
    total_dist = 0.0
    for i in range(len(points) - 1):
        total_dist += calculate_distance(points[i], points[i + 1])
        
    return total_dist