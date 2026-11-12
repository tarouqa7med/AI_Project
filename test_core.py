# test_core.py
"""
سكربت اختبار وحدات المحرك الأساسي (Core Engine Testing Script).
"""

from core.city import create_sample_city
from core.distance import calculate_distance, calculate_route_distance
from core.battery import calculate_energy_consumption, has_sufficient_battery, consume_battery
from core.charging import calculate_charging_time_minutes
from core.constraints import check_vehicle_capacity, check_battery_for_leg, check_customer_time_window, get_time_window_status
from core.fitness import calculate_fitness

def run_tests():
    print("=" * 60)
    print("      اختبار المحرك الأساسي - Stage 3: Core Engine Tests")
    print("=" * 60)
    
    city = create_sample_city()
    v1 = city.vehicles[0]
    s1 = city.stations[0]
    
    # 1. Distance Tests
    p1 = (0, 0)
    p2 = (3, 4)
    dist = calculate_distance(p1, p2)
    print(f"\n[1] Distance Test:")
    print(f"    - Distance (0,0) to (3,4): {dist:.2f} km (Expected: 5.00)")
    assert abs(dist - 5.0) < 1e-5, "فشل اختبار المسافة بين نقطتين"

    route = [(0, 0), (3, 4), (6, 4)]
    route_dist = calculate_route_distance(route)
    print(f"    - Route Distance (0,0)->(3,4)->(6,4): {route_dist:.2f} km (Expected: 8.00)")
    assert abs(route_dist - 8.0) < 1e-5, "فشل اختبار مسافة المسار"

    # 2. Energy & Battery Tests
    print(f"\n[2] Energy & Battery Tests:")
    energy = calculate_energy_consumption(10.0, v1)
    print(f"    - Energy for 10 km (V1): {energy:.2f} kWh (Expected: 2.00)")
    assert abs(energy - 2.0) < 1e-5, "فشل اختبار استهلاك الطاقة"

    suff = has_sufficient_battery(60.0, 10.0, v1)
    print(f"    - Has battery (60 kWh available, 10 km needed): {suff} (Expected: True)")
    assert suff, "فشل اختبار كفاية البطارية"

    rem = consume_battery(60.0, 10.0, v1)
    print(f"    - Battery left after 10 km: {rem:.2f} kWh (Expected: 58.00)")
    assert abs(rem - 58.0) < 1e-5, "فشل اختبار اقتطاع البطارية"

    # 3. Charging Test
    print(f"\n[3] Charging Test:")
    chg_time = calculate_charging_time_minutes(10.0, 20.0, s1, charging_efficiency=0.90)
    print(f"    - Charging 10 kWh at S1 (50kW, 90% eff): {chg_time:.2f} min (Expected: ~13.33)")
    assert abs(chg_time - 13.33333) < 1e-2, "فشل اختبار زمن الشحن"

    # 4. Capacity & Time Window Tests
    print(f"\n[4] Capacity & Time Window Tests:")
    cust_sample = city.customers[:3]
    cap_ok = check_vehicle_capacity(cust_sample, v1)
    print(f"    - Capacity Check (C1..C3 demand vs V1 max load): {cap_ok} (Expected: True)")

    c1 = city.customers[0] # ready=480, due=600
    st_early = get_time_window_status(450, c1)
    st_ontime = get_time_window_status(500, c1)
    st_late = get_time_window_status(650, c1)
    print(f"    - Status at 450m (ready 480m): '{st_early}' (Expected: 'early')")
    print(f"    - Status at 500m (ready 480m, due 600m): '{st_ontime}' (Expected: 'on_time')")
    print(f"    - Status at 650m (due 600m): '{st_late}' (Expected: 'late')")

    # 5. Fitness Test
    print(f"\n[5] Fitness Test:")
    fit_val = calculate_fitness(
        total_distance_km=10.0,
        total_travel_time_minutes=60.0,
        total_energy_kwh=10.0,
        total_charging_time_minutes=30.0,
        penalty=0.0
    )
    print(f"    - Normalized Fitness Score: {fit_val:.2f} (Expected: 4.00)")
    assert abs(fit_val - 4.0) < 1e-5, "فشل اختبار دالة Fitness"

    print("\n" + "=" * 60)
    print("      جميع اختبارات Stage 3 مرت بنجاح 100%! 🎉")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()