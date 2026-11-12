# algorithms/genetic.py
"""
وحدة الخوارزمية الجينية (Genetic Algorithm).
تقوم بتحسين المسارات من خلال التطور الطبيعي (Selection, Crossover, Mutation).
"""

import random
from typing import List, Tuple
from core.distance import calculate_distance
from core.battery import calculate_energy_consumption
from core.charging import calculate_charging_time_minutes
from core.route import Route
from core.solution import Solution

class GeneticAlgorithm:
    def __init__(self, city, pop_size=50, generations=100, mutation_rate=0.1):
        """
        إعدادات الخوارزمية الجينية.
        pop_size: حجم المجتمع (عدد الحلول في كل جيل).
        generations: عدد الأجيال (كم مرة سنتطور).
        mutation_rate: احتمالية حدوث طفرة (0.1 يعني 10%).
        """
        self.city = city
        self.pop_size = pop_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.speed_kmh = 60.0

    def _decode_chromosome(self, chromosome: List) -> Solution:
        """
        تحويل الكروموسوم (ترتيب العملاء) إلى مسارات (Routes) فعلية للسيارات.
        تمشي على العملاء بالترتيب، لو السيارة الحالية اتملت، تنقل على اللي بعدها.
        """
        routes = []
        cust_idx = 0
        
        for vehicle in self.city.vehicles:
            if cust_idx >= len(chromosome):
                break # خلصنا كل العملاء
                
            route = Route(vehicle)
            route.stops = [self.city.depot]
            
            current_load = 0.0
            current_battery = vehicle.initial_battery_kwh
            current_time = 0.0
            current_node = self.city.depot
            
            while cust_idx < len(chromosome):
                customer = chromosome[cust_idx]
                
                # فحص مبدئي للقيود قبل إضافة العميل
                if current_load + customer.demand_kg > vehicle.max_load_kg:
                    break # الحمولة تجاوزت الحد، اقفل المسار وانقل للسيارة التالية
                    
                dist_to_cust = calculate_distance(current_node, customer)
                travel_time = (dist_to_cust / self.speed_kmh) * 60.0
                if current_time + travel_time > customer.due_time:
                    break # هنتأخر على العميل ده، اقفل المسار
                    
                # فحص البطارية
                dist_to_depot = calculate_distance(customer, self.city.depot)
                energy_needed = calculate_energy_consumption(dist_to_cust + dist_to_depot, vehicle)
                
                if current_battery < energy_needed:
                    # محتاجين شحن! ندور على أقرب محطة
                    best_station = None
                    best_station_dist = float('inf')
                    
                    for station in self.city.stations:
                        d_station = calculate_distance(current_node, station)
                        e_station = calculate_energy_consumption(d_station, vehicle)
                        if current_battery >= e_station and d_station < best_station_dist:
                            best_station_dist = d_station
                            best_station = station
                            
                    if best_station:
                        route.stops.append(best_station)
                        current_node = best_station
                        
                        t_time = (best_station_dist / self.speed_kmh) * 60.0
                        current_time += t_time
                        current_battery -= calculate_energy_consumption(best_station_dist, vehicle)
                        
                        target_battery = vehicle.battery_capacity_kwh * vehicle.battery_health
                        current_time += calculate_charging_time_minutes(current_battery, target_battery, best_station)
                        current_battery = target_battery
                        
                        # بعد الشحن، نحسب المسافة للعميل من المحطة
                        dist_to_cust = calculate_distance(current_node, customer)
                    else:
                        break # مفيش محطة قريبة والبطارية ضعيفة، اقفل المسار
                
                # إذا وصلنا هنا، العميل صالح للإضافة
                route.stops.append(customer)
                current_node = customer
                current_load += customer.demand_kg
                current_battery -= calculate_energy_consumption(dist_to_cust, vehicle)
                
                arrival_time = current_time + (dist_to_cust / self.speed_kmh) * 60.0
                wait_time = max(0.0, customer.ready_time - arrival_time)
                current_time = arrival_time + wait_time + customer.service_minutes
                
                cust_idx += 1
                
            route.stops.append(self.city.depot)
            routes.append(route)
            
        solution = Solution(routes)
        solution.evaluate(self.city.customers)
        return solution

    def _order_crossover(self, parent1: List, parent2: List) -> List:
        """
        Order Crossover (OX): 
        يأخذ جزء من الأب الأول ويضعه في الابن، ويكمل الباقي من الأب الثاني 
        بنفس الترتيب الأصلي لضمان عدم تكرار العملاء أو نسيانهم.
        """
        size = len(parent1)
        p1, p2 = sorted(random.sample(range(size), 2))
        
        child = [None] * size
        # نسخ الجزء المختار من الأب الأول
        child[p1:p2+1] = parent1[p1:p2+1]
        
        # استكمال الباقي من الأب الثاني
        pointer = 0
        for cust in parent2:
            if cust not in child:
                while child[pointer] is not None:
                    pointer += 1
                child[pointer] = cust
                
        return child

    def _mutate(self, chromosome: List) -> List:
        """Swap Mutation: تبديل عشوائي بين عميلين لإنتاج حلول جديدة."""
        if random.random() < self.mutation_rate:
            idx1, idx2 = random.sample(range(len(chromosome)), 2)
            chromosome[idx1], chromosome[idx2] = chromosome[idx2], chromosome[idx1]
        return chromosome

    def solve(self) -> Solution:
        """التشغيل الرئيسي للخوارزمية الجينية."""
        # 1. إنشاء الجيل الأول (Initial Population) بشكل عشوائي
        population = []
        for _ in range(self.pop_size):
            chrom = list(self.city.customers)
            random.shuffle(chrom)
            population.append(chrom)
            
        best_solution = None
        best_fitness = float('inf')

        # 2. التطور عبر الأجيال
        for gen in range(self.generations):
            # تقييم الجيل الحالي
            pop_solutions = [(chrom, self._decode_chromosome(chrom)) for chrom in population]
            pop_solutions.sort(key=lambda x: x[1].fitness_score)
            
            # حفظ أفضل حل تم العثور عليه
            if pop_solutions[0][1].fitness_score < best_fitness:
                best_fitness = pop_solutions[0][1].fitness_score
                best_solution = pop_solutions[0][1]
                
            # إنشاء الجيل الجديد
            new_population = []
            
            # النخبة (Elitism): ننقل أفضل 2 كروموسومات للجيل الجديد مباشرة لحفظ أحسن الصفات
            new_population.append(pop_solutions[0][0])
            new_population.append(pop_solutions[1][0])
            
            # توليد باقي الجيل
            while len(new_population) < self.pop_size:
                # Tournament Selection (نختار أحسن واحد من 3 عشوائيين كأب)
                tour1 = random.sample(pop_solutions, 3)
                tour2 = random.sample(pop_solutions, 3)
                parent1 = min(tour1, key=lambda x: x[1].fitness_score)[0]
                parent2 = min(tour2, key=lambda x: x[1].fitness_score)[0]
                
                # Crossover & Mutation
                child = self._order_crossover(parent1, parent2)
                child = self._mutate(child)
                
                new_population.append(child)
                
            population = new_population

        return best_solution