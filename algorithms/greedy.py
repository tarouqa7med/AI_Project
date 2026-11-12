# algorithms/greedy.py
"""
وحدة الخوارزمية الجشعة (Greedy Algorithm).
تستخدم كخط أساس (Baseline) للمقارنة مع الخوارزميات الذكية.
"""

from core.distance import calculate_distance
from core.route import Route
from core.solution import Solution
from core.battery import calculate_energy_consumption
from core.charging import calculate_charging_time_minutes

class GreedyAlgorithm:
    def __init__(self, city):
        self.city = city
        self.speed_kmh = 60.0  # نفس السرعة المستخدمة في Route

    def solve(self) -> Solution:
        """
        تقوم هذه الدالة ببناء الحل خطوة بخطوة لكل سيارة متاحة.
        """
        # نضع كل العملاء في قائمة "لم تتم زيارتهم"
        unvisited = list(self.city.customers)
        routes = []
        
        # نمر على سيارات الأسطول واحدة بواحدة
        for vehicle in self.city.vehicles:
            # لو خلصنا كل العملاء، مفيش داعي نستخدم باقي العربيات
            if not unvisited:
                break
            
            # نجهز مسار جديد للسيارة الحالية
            route = Route(vehicle)
            route.stops = [self.city.depot]
            
            current_node = self.city.depot
            current_load = 0.0
            current_battery = vehicle.initial_battery_kwh
            current_time = 0.0
            
            while unvisited:
                best_customer = None
                best_dist = float('inf')
                needs_charging = False
                
                # 1. البحث عن أقرب عميل متاح وصالح للزيارة
                for customer in unvisited:
                    # أ. فحص الحمولة
                    if current_load + customer.demand_kg > vehicle.max_load_kg:
                        continue
                        
                    dist_to_cust = calculate_distance(current_node, customer)
                    
                    # ب. فحص الوقت (هل هنلحق نوصل قبل due_time؟)
                    travel_time = (dist_to_cust / self.speed_kmh) * 60.0
                    arrival_time = current_time + travel_time
                    if arrival_time > customer.due_time:
                        continue
                        
                    # ج. فحص البطارية (يجب أن تكفي للوصول للعميل والعودة للـ Depot)
                    dist_cust_to_depot = calculate_distance(customer, self.city.depot)
                    energy_needed = calculate_energy_consumption(dist_to_cust + dist_cust_to_depot, vehicle)
                    
                    if current_battery < energy_needed:
                        # العميل مناسب كحمولة ووقت، لكن البطارية مش هتكفي!
                        # نعطي إشارة إننا محتاجين نشحن.
                        needs_charging = True
                        continue
                        
                    # د. لو العميل تجاوز كل القيود، هل هو الأقرب؟
                    if dist_to_cust < best_dist:
                        best_dist = dist_to_cust
                        best_customer = customer
                        
                # 2. اتخاذ القرار
                if best_customer:
                    # لقينا عميل مناسب! نروحلـه
                    route.stops.append(best_customer)
                    unvisited.remove(best_customer)
                    
                    current_node = best_customer
                    current_load += best_customer.demand_kg
                    current_battery -= calculate_energy_consumption(best_dist, vehicle)
                    
                    travel_time = (best_dist / self.speed_kmh) * 60.0
                    arrival_time = current_time + travel_time
                    wait_time = max(0.0, best_customer.ready_time - arrival_time)
                    current_time = arrival_time + wait_time + best_customer.service_minutes
                    
                elif needs_charging:
                    # ملوناش عميل لأن البطارية ضعيفة -> نروح لأقرب محطة شحن
                    best_station = None
                    best_station_dist = float('inf')
                    
                    for station in self.city.stations:
                        dist_to_station = calculate_distance(current_node, station)
                        energy_to_station = calculate_energy_consumption(dist_to_station, vehicle)
                        
                        # نتأكد إن البطارية تكفي للوصول للمحطة أساساً
                        if current_battery >= energy_to_station and dist_to_station < best_station_dist:
                            best_station_dist = dist_to_station
                            best_station = station
                            
                    if best_station:
                        route.stops.append(best_station)
                        current_node = best_station
                        
                        # تحديث الوقت والبطارية للوصول للمحطة
                        travel_time = (best_station_dist / self.speed_kmh) * 60.0
                        current_time += travel_time
                        current_battery -= calculate_energy_consumption(best_station_dist, vehicle)
                        
                        # نشحن السيارة للحد الأقصى الفعال
                        target_battery = vehicle.battery_capacity_kwh * vehicle.battery_health
                        charge_time = calculate_charging_time_minutes(current_battery, target_battery, best_station)
                        current_time += charge_time
                        current_battery = target_battery
                    else:
                        # البطارية ضعيفة جداً لدرجة مش قادرين نوصل لمحطة شحن!
                        break
                else:
                    # مفيش عملاء صالحين (إما الحمولة اتملت أو الوقت اتأخر)
                    break
                    
            # في نهاية وردية السيارة، نرجعها للـ Depot
            route.stops.append(self.city.depot)
            routes.append(route)
            
        # نجمع المسارات في حل واحد ونقيمه
        solution = Solution(routes)
        solution.evaluate(self.city.customers)
        return solution