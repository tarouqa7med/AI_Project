# test_ma.py
from core.city import create_sample_city
from algorithms.memetic import MemeticAlgorithm

def test_memetic_algorithm():
    print("=" * 60)
    print("      Testing Memetic Algorithm (MA)")
    print("=" * 60)
    
    city = create_sample_city()
    
    # 50 كروموسوم، 50 جيل، 50% احتمالية تطبيق البحث المحلي
    ma = MemeticAlgorithm(city, pop_size=50, generations=50, local_search_rate=0.5)
    
    print("جارِ التحسين المتقدم باستخدام الخوارزمية الميمية (قد يستغرق وقتاً أطول قليلاً)...")
    best_solution = ma.solve()
    
    # طباعة أفضل نتيجة
    best_solution.print_summary()

if __name__ == "__main__":
    test_memetic_algorithm()