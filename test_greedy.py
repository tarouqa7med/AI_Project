# test_greedy.py
from core.city import create_sample_city
from algorithms.greedy import GreedyAlgorithm

def test_greedy_baseline():
    print("=" * 60)
    print("      Testing Greedy Algorithm (Baseline) ")
    print("=" * 60)
    
    # 1. إنشاء المدينة
    city = create_sample_city()
    
    # 2. تشغيل الخوارزمية الجشعة
    optimizer = GreedyAlgorithm(city)
    solution = optimizer.solve()
    
    # 3. طباعة النتيجة
    solution.print_summary()

if __name__ == "__main__":
    test_greedy_baseline()