# algorithms/memetic.py
"""
وحدة الخوارزمية الميمية (Memetic Algorithm).
تجمع بين التطور الطبيعي (GA) والتحسين المحلي (Local Search - 2-opt).
"""

import random
from typing import List
from algorithms.genetic import GeneticAlgorithm
from core.solution import Solution

class MemeticAlgorithm(GeneticAlgorithm):
    def __init__(self, city, pop_size=50, generations=50, mutation_rate=0.1, local_search_rate=0.5):
        """
        local_search_rate: احتمالية تطبيق الـ Local Search على الأبناء الجدد (50%).
        """
        super().__init__(city, pop_size, generations, mutation_rate)
        self.local_search_rate = local_search_rate

    def _local_search_2opt(self, chromosome: List) -> List:
        """
        Local Search (2-opt) مبسط:
        نجرب عكس ترتيب جزء من الكروموسوم. إذا أعطى Fitness أفضل، نحتفظ به.
        للحفاظ على سرعة البرنامج، نجرب عدداً محدوداً من التبديلات بدلاً من فحص كل الاحتمالات.
        """
        best_chrom = chromosome.copy()
        best_sol = self._decode_chromosome(best_chrom)
        best_fitness = best_sol.fitness_score

        # نجرب 3 محاولات عشوائية للـ 2-opt على الكروموسوم
        for _ in range(3):
            if len(chromosome) >= 2:
                # نختار نقطتين عشوائيتين في المسار
                i, j = sorted(random.sample(range(len(chromosome)), 2))
                
                temp_chrom = best_chrom.copy()
                # عكس الترتيب بين النقطتين (Reverse)
                temp_chrom[i:j+1] = reversed(temp_chrom[i:j+1])
                
                # تقييم الكروموسوم الجديد
                temp_sol = self._decode_chromosome(temp_chrom)
                
                # لو التبديل جاب نتيجة أحسن، نعتمد الكروموسوم الجديد
                if temp_sol.is_feasible and temp_sol.fitness_score < best_fitness:
                    best_fitness = temp_sol.fitness_score
                    best_chrom = temp_chrom
                    
        return best_chrom

    def solve(self) -> Solution:
        """التشغيل الرئيسي للخوارزمية الميمية."""
        # 1. إنشاء الجيل الأول عشوائياً
        population = []
        for _ in range(self.pop_size):
            chrom = list(self.city.customers)
            random.shuffle(chrom)
            population.append(chrom)
            
        best_solution = None
        best_fitness = float('inf')

        # 2. التطور عبر الأجيال
        for gen in range(self.generations):
            pop_solutions = [(chrom, self._decode_chromosome(chrom)) for chrom in population]
            pop_solutions.sort(key=lambda x: x[1].fitness_score)
            
            # حفظ أفضل حل
            if pop_solutions[0][1].fitness_score < best_fitness:
                best_fitness = pop_solutions[0][1].fitness_score
                best_solution = pop_solutions[0][1]
                
            new_population = []
            # النخبة (Elitism): نحتفظ بأفضل 2
            new_population.append(pop_solutions[0][0])
            new_population.append(pop_solutions[1][0])
            
            while len(new_population) < self.pop_size:
                tour1 = random.sample(pop_solutions, 3)
                tour2 = random.sample(pop_solutions, 3)
                parent1 = min(tour1, key=lambda x: x[1].fitness_score)[0]
                parent2 = min(tour2, key=lambda x: x[1].fitness_score)[0]
                
                # التزاوج والطفرة (من الـ GA)
                child = self._order_crossover(parent1, parent2)
                child = self._mutate(child)
                
                # الإضافة الجديدة (اللمسة السحرية للـ MA): التحسين المحلي
                if random.random() < self.local_search_rate:
                    child = self._local_search_2opt(child)
                    
                new_population.append(child)
                
            population = new_population

        return best_solution