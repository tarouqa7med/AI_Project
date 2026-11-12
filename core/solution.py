# core/solution.py
"""
وحدة تمثيل الحل الشامل لأسطول السيارات (Fleet Solution Representation).
"""

from typing import List, Any
from core.route import Route
from core.fitness import calculate_fitness

class Solution:
    def __init__(self, routes: List[Route]):
        """
        يأخذ قائمة من المسارات (مسار لكل سيارة مستخدمة).
        """
        self.routes = routes
        
        # المؤشرات الإجمالية للحل
        self.total_distance_km = 0.0
        self.total_travel_time_minutes = 0.0
        self.total_energy_kwh = 0.0
        self.total_charging_time_minutes = 0.0
        
        self.fitness_score = float('inf')  # مبدئياً أسوأ قيمة (لاننا بنبحث عن أقل Cost)
        self.is_feasible = True
        self.violations: List[str] = []

    def evaluate(self, all_customers: List[Any]):
        """
        تقييم الحل الشامل:
        - تقييم كل مسار فردي.
        - التأكد من تغطية جميع العملاء وعدم التكرار.
        - حساب دالة Fitness.
        """
        self.total_distance_km = 0.0
        self.total_travel_time_minutes = 0.0
        self.total_energy_kwh = 0.0
        self.total_charging_time_minutes = 0.0
        self.is_feasible = True
        self.violations = []
        
        visited_customers = []

        # 1. تقييم كل مسار على حدة وجمع نتائجه
        for route in self.routes:
            route.evaluate()
            
            self.total_distance_km += route.total_distance_km
            self.total_travel_time_minutes += route.total_time_overall 
            self.total_energy_kwh += route.total_energy_kwh
            self.total_charging_time_minutes += route.total_charging_time_minutes
            
            # إذا كان أي مسار غير صالح، الحل كله يعتبر غير صالح
            if not route.is_feasible:
                self.is_feasible = False
                self.violations.extend(route.violations)
            
            # استخراج العملاء الذين تمت زيارتهم في هذا المسار فقط
            for stop in route.stops:
                if hasattr(stop, 'customer_id'):
                    visited_customers.append(stop.customer_id)

        # 2. فحص قيد تغطية العملاء (Unassigned or Duplicated)
        all_customer_ids = [c.customer_id for c in all_customers]
        
        missing = set(all_customer_ids) - set(visited_customers)
        if missing:
            self.is_feasible = False
            self.violations.append(f"هناك عملاء لم تتم زيارتهم: {missing}")
            
        if len(visited_customers) != len(set(visited_customers)):
            self.is_feasible = False
            self.violations.append("هناك عملاء تمت زيارتهم أكثر من مرة (Duplicate Visits).")

        # 3. حساب قيمة الـ Fitness الشاملة
        # نضع عقوبة ضخمة (Penalty) إذا كان الحل غير صالح حتى تتجنبه الخوارزمية الجينية لاحقاً
        penalty_value = 10000.0 if not self.is_feasible else 0.0
        
        self.fitness_score = calculate_fitness(
            total_distance_km=self.total_distance_km,
            total_travel_time_minutes=self.total_travel_time_minutes,
            total_energy_kwh=self.total_energy_kwh,
            total_charging_time_minutes=self.total_charging_time_minutes,
            penalty=penalty_value
        )

    def print_summary(self):
        """طباعة تقرير شامل للحل."""
        print("=" * 60)
        print("                 SOLUTION SUMMARY")
        print("=" * 60)
        print(f"Total Distance:      {self.total_distance_km:.2f} km")
        print(f"Total Time:          {self.total_travel_time_minutes:.2f} min")
        print(f"Total Energy:        {self.total_energy_kwh:.2f} kWh")
        print(f"Total Charging Time: {self.total_charging_time_minutes:.2f} min")
        print(f"Feasible:            {self.is_feasible}")
        print(f"Fitness Score:       {self.fitness_score:.2f}")
        if not self.is_feasible:
            print(f"Violations:          {', '.join(self.violations)}")
        print("=" * 60)
        
        for i, route in enumerate(self.routes):
            print(f"Route {i + 1}:")
            route.print_summary()
            print("-" * 40)