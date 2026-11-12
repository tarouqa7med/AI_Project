# test_route.py
from core.city import create_sample_city
from core.route import Route

def test_route_simulation():
    # 1. جلب بيانات المدينة
    city = create_sample_city()
    depot = city.depot
    v1 = city.vehicles[0]
    
    c1 = city.customers[0] # C1
    c2 = city.customers[1] # C2
    s1 = city.stations[0]  # S1
    
    # 2. إنشاء مسار صالح (Feasible Route)
    print("\n--- Test 1: Feasible Route ---")
    route1 = Route(v1)
    # مسار: Depot -> C1 -> C2 -> Depot
    route1.stops = [depot, c1, c2, depot]
    route1.evaluate()
    route1.print_summary()

    # 3. إنشاء مسار يكسر القيود (Infeasible Route - وزن زايد وبطارية هتنفد بسبب مسافات وهمية)
    print("\n--- Test 2: Infeasible Route (Overweight & Battery) ---")
    route2 = Route(v1)
    # هنجمع أول 8 عملاء (مجموع أوزانهم أكبر من 250 كجم حمولة V1)
    route2.stops = [depot] + city.customers[:8] + [depot]
    route2.evaluate()
    route2.print_summary()

if __name__ == "__main__":
    test_route_simulation()