# test_ga.py
from core.city import create_sample_city
from algorithms.genetic import GeneticAlgorithm

def test_genetic_algorithm():
    print("=" * 60)
    print("      Testing Genetic Algorithm (GA)")
    print("=" * 60)
    
    city = create_sample_city()
    
    # هنشغل الخوارزمية الجينية: 50 كروموسوم في كل جيل، لمدة 50 جيل
    ga = GeneticAlgorithm(city, pop_size=50, generations=50, mutation_rate=0.1)
    
    print("جارِ تحسين المسارات باستخدام التطور الطبيعي (قد يستغرق بضع ثوانٍ)...")
    best_solution = ga.solve()
    
    # طباعة أفضل نتيجة وصلها التطور
    best_solution.print_summary()

if __name__ == "__main__":
    test_genetic_algorithm()