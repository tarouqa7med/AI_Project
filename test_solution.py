# test_solution.py
from core.city import create_sample_city
from core.route import Route
from core.solution import Solution

def test_full_solution():
    city = create_sample_city()
    
    # هنجيب السيارتين الموجودين في النظام
    v1 = city.vehicles[0]
    v2 = city.vehicles[1]
    
    # 1. إنشاء مسار للسيارة الأولى (تزور أول 5 عملاء)
    route1 = Route(v1)
    route1.stops = [city.depot] + city.customers[:5] + [city.depot]
    
    # 2. إنشاء مسار للسيارة الثانية (تزور الـ 5 عملاء الباقيين)
    route2 = Route(v2)
    route2.stops = [city.depot] + city.customers[5:] + [city.depot]
    
    # 3. جمع المسارين في حل واحد
    sol = Solution([route1, route2])
    
    # 4. التقييم
    sol.evaluate(city.customers)
    
    # 5. طباعة النتيجة
    sol.print_summary()

if __name__ == "__main__":
    test_full_solution()