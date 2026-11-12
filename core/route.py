# core/route.py
"""
وحدة تمثيل المسار الفردي للسيارة (Single Vehicle Route Representation).
"""

from typing import List, Any
from core.distance import calculate_distance
from core.battery import calculate_energy_consumption
from core.charging import calculate_charging_time_minutes
from core.constraints import check_vehicle_capacity

# نفترض سرعة متوسطة للسيارة لتسهيل حساب وقت السفر (مثلاً 60 كم/ساعة يعني 1 كم = 1 دقيقة)
# يمكن تعديل هذا الثابت لاحقاً بناءً على متطلبات أعمق.
VEHICLE_SPEED_KMH = 60.0 

class Route:
    def __init__(self, vehicle: Any):
        """
        كل مسار يكون مخصصاً لسيارة معينة.
        """
        self.vehicle = vehicle
        self.stops: List[Any] = []  # قائمة النقاط (Depot, Customer, Station)
        
        # المقاييس الإجمالية للمسار
        self.total_distance_km = 0.0
        self.total_travel_time_minutes = 0.0
        self.total_service_time_minutes = 0.0
        self.total_waiting_time_minutes = 0.0
        self.total_charging_time_minutes = 0.0
        self.total_energy_kwh = 0.0
        
        # حالة الصلاحية (هل المسار ينتهك أي قيود؟)
        self.is_feasible = True
        self.violations: List[str] = []

    def evaluate(self):
        """
        تقوم هذه الدالة بمحاكاة الرحلة خطوة بخطوة بالترتيب بناءً على محتويات self.stops.
        تحسب المسافات، الوقت، استهلاك البطارية، وتتحقق من القيود.
        """
        # 1. تصفير العدادات قبل المحاكاة
        self.total_distance_km = 0.0
        self.total_travel_time_minutes = 0.0
        self.total_service_time_minutes = 0.0
        self.total_waiting_time_minutes = 0.0
        self.total_charging_time_minutes = 0.0
        self.total_energy_kwh = 0.0
        self.is_feasible = True
        self.violations = []

        # إذا لم يكن هناك مسار (أقل من نقطتين)، ننهي التقييم
        if len(self.stops) < 2:
            return

        # 2. فحص قيد الحمولة القصوى
        # نجمع فقط العناصر التي تمتلك خاصية 'demand_kg' (وهم العملاء)
        customers_only = [stop for stop in self.stops if hasattr(stop, 'demand_kg')]
        if not check_vehicle_capacity(customers_only, self.vehicle):
            self.is_feasible = False
            self.violations.append(f"تجاوز الحمولة القصوى للسيارة {self.vehicle.vehicle_id}.")

        # 3. متغيرات الحالة أثناء المحاكاة
        current_time = 0.0
        current_battery = self.vehicle.initial_battery_kwh

        # 4. حلقة المحاكاة (من نقطة للنقطة التي تليها)
        for i in range(len(self.stops) - 1):
            current_node = self.stops[i]
            next_node = self.stops[i + 1]

            # أ. السفر من النقطة الحالية للتالية
            dist = calculate_distance(current_node, next_node)
            self.total_distance_km += dist
            
            travel_time = (dist / VEHICLE_SPEED_KMH) * 60.0
            self.total_travel_time_minutes += travel_time
            current_time += travel_time
            
            # ب. استهلاك البطارية
            energy_used = calculate_energy_consumption(dist, self.vehicle)
            self.total_energy_kwh += energy_used
            current_battery -= energy_used
            
            if current_battery < 0:
                self.is_feasible = False
                stop_name = getattr(next_node, 'customer_id', getattr(next_node, 'station_id', 'Depot'))
                self.violations.append(f"نفاد البطارية عند التوجه إلى {stop_name}.")
                current_battery = 0.0 # لتجنب قيم سالبة في الحسابات اللاحقة

            # ج. الإجراء عند الوصول للنقطة التالية
            if hasattr(next_node, 'customer_id'):
                # وصلنا عند عميل
                if current_time < next_node.ready_time:
                    # وصول مبكر -> انتظار
                    wait_time = next_node.ready_time - current_time
                    self.total_waiting_time_minutes += wait_time
                    current_time += wait_time
                
                if current_time > next_node.due_time:
                    # تأخير -> انتهاك قيد الوقت
                    self.is_feasible = False
                    self.violations.append(f"التأخر عن الموعد النهائي للعميل {next_node.customer_id}.")
                
                # وقت الخدمة (تنزيل الطلب)
                current_time += next_node.service_minutes
                self.total_service_time_minutes += next_node.service_minutes
                
            elif hasattr(next_node, 'station_id'):
                # وصلنا عند محطة شحن -> نشحن السيارة للسعة الفعالة القصوى
                target_battery = self.vehicle.battery_capacity_kwh * self.vehicle.battery_health
                charge_time = calculate_charging_time_minutes(current_battery, target_battery, next_node)
                
                self.total_charging_time_minutes += charge_time
                current_time += charge_time
                current_battery = target_battery # البطارية اتملت
                
        # إجمالي وقت الرحلة = وقت السفر + الخدمة + الانتظار + الشحن
        self.total_time_overall = (self.total_travel_time_minutes + 
                                   self.total_service_time_minutes + 
                                   self.total_waiting_time_minutes + 
                                   self.total_charging_time_minutes)

    def print_summary(self):
        """دالة مساعدة لطباعة تفاصيل المسار بعد التقييم."""
        path_names = []
        for stop in self.stops:
            name = getattr(stop, 'customer_id', getattr(stop, 'station_id', 'Depot'))
            path_names.append(name)
            
        print(f"Vehicle: {self.vehicle.vehicle_id} | Path: {' -> '.join(path_names)}")
        print(f"Distance: {self.total_distance_km:.2f} km | Energy: {self.total_energy_kwh:.2f} kWh")
        print(f"Total Time: {self.total_time_overall:.2f} min (Travel: {self.total_travel_time_minutes:.2f}, Service: {self.total_service_time_minutes:.2f}, Wait: {self.total_waiting_time_minutes:.2f}, Charge: {self.total_charging_time_minutes:.2f})")
        print(f"Feasible: {self.is_feasible}")
        if not self.is_feasible:
            print(f"Violations: {', '.join(self.violations)}")