# compare_algorithms.py
"""
وحدة تقييم ومقارنة الخوارزميات (Stage 8).
تقوم بتشغيل الثلاث خوارزميات واستخراج المقاييس ورسم المخططات البيانية للمقارنة.
"""

import matplotlib.pyplot as plt
import numpy as np
from core.city import create_sample_city
from algorithms.greedy import GreedyAlgorithm
from algorithms.genetic import GeneticAlgorithm
from algorithms.memetic import MemeticAlgorithm

def run_comparison():
    print("=" * 60)
    print("      جاري تقييم ومقارنة الخوارزميات... يرجى الانتظار")
    print("=" * 60)
    
    city = create_sample_city()
    
    # 1. تشغيل الخوارزمية الجشعة
    print("1. تشغيل الخوارزمية الجشعة (Greedy)...")
    greedy = GreedyAlgorithm(city)
    sol_greedy = greedy.solve()
    
    # 2. تشغيل الخوارزمية الجينية
    print("2. تشغيل الخوارزمية الجينية (GA)...")
    ga = GeneticAlgorithm(city, pop_size=50, generations=50)
    sol_ga = ga.solve()
    
    # 3. تشغيل الخوارزمية الميمية
    print("3. تشغيل الخوارزمية الميمية (MA)...")
    ma = MemeticAlgorithm(city, pop_size=50, generations=50, local_search_rate=0.5)
    sol_ma = ma.solve()
    
    print("\nتم الانتهاء من الحسابات! جاري تجهيز الرسوم البيانية...")

    # تجهيز البيانات للرسم
    algorithms = ['Greedy', 'GA', 'MA']
    colors = ['#3498db', '#e67e22', '#2ecc71'] # أزرق، برتقالي، أخضر
    
    distances = [sol_greedy.total_distance_km, sol_ga.total_distance_km, sol_ma.total_distance_km]
    times = [sol_greedy.total_travel_time_minutes, sol_ga.total_travel_time_minutes, sol_ma.total_travel_time_minutes]
    energies = [sol_greedy.total_energy_kwh, sol_ga.total_energy_kwh, sol_ma.total_energy_kwh]
    fitness_scores = [sol_greedy.fitness_score, sol_ga.fitness_score, sol_ma.fitness_score]

    # إنشاء نافذة الرسوم البيانية (2x2 Grid)
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))
    fig.canvas.manager.set_window_title('EV Fleet Routing - Algorithms Comparison')
    fig.suptitle('Comparison of Routing Algorithms (Greedy vs GA vs MA)', fontsize=16, fontweight='bold')

    # 1. رسم المسافة
    axs[0, 0].bar(algorithms, distances, color=colors)
    axs[0, 0].set_title('Total Distance (km)\n(Lower is Better)')
    axs[0, 0].set_ylabel('Kilometers')
    for i, v in enumerate(distances):
        axs[0, 0].text(i, v + 0.5, f"{v:.2f}", ha='center')

    # 2. رسم الوقت
    axs[0, 1].bar(algorithms, times, color=colors)
    axs[0, 1].set_title('Total Travel & Wait Time (min)\n(Lower is Better)')
    axs[0, 1].set_ylabel('Minutes')
    for i, v in enumerate(times):
        axs[0, 1].text(i, v + 10, f"{v:.2f}", ha='center')

    # 3. رسم الطاقة المستهلكة
    axs[1, 0].bar(algorithms, energies, color=colors)
    axs[1, 0].set_title('Total Energy Consumption (kWh)\n(Lower is Better)')
    axs[1, 0].set_ylabel('kWh')
    for i, v in enumerate(energies):
        axs[1, 0].text(i, v + 0.2, f"{v:.2f}", ha='center')

    # 4. رسم الـ Fitness Score
    axs[1, 1].bar(algorithms, fitness_scores, color=colors)
    axs[1, 1].set_title('Overall Fitness Score\n(Lower is Better)')
    axs[1, 1].set_ylabel('Score')
    for i, v in enumerate(fitness_scores):
        axs[1, 1].text(i, v + 0.5, f"{v:.2f}", ha='center')

    plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # لضبط المسافات بين الرسومات
    plt.show()

if __name__ == "__main__":
    run_comparison()