# gui/app.py
"""
وحدة واجهة المستخدم الرئيسية (Main GUI Application).
تم ربطها بالخوارزميات ورسم المسارات.
"""

import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from core.city import create_sample_city
from algorithms.greedy import GreedyAlgorithm
from algorithms.genetic import GeneticAlgorithm
from algorithms.memetic import MemeticAlgorithm

class EVFleetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("EV Fleet Optimization System")
        self.root.geometry("1050x700")
        
        # جلب بيانات المدينة
        self.city = create_sample_city()
        
        # ألوان مسارات السيارات (البرتقالي للسيارة الأولى، البنفسجي للثانية)
        self.route_colors = ['#ff7f0e', '#9467bd', '#8c564b', '#e377c2']
        
        # بناء الواجهة
        self._create_widgets()
        self._draw_initial_city_map()

    def _create_widgets(self):
        """إنشاء وتقسيم الواجهة إلى لوحة تحكم يسارية وخريطة يمينية."""
        
        # 1. لوحة التحكم (Control Panel) - يسار
        self.control_frame = ttk.LabelFrame(self.root, text="Optimization Controls", width=250)
        self.control_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        
        ttk.Label(self.control_frame, text="اختر الخوارزمية:").pack(pady=(10, 5), anchor=tk.W, padx=5)
        
        self.algo_var = tk.StringVar(value="Greedy")
        ttk.Radiobutton(self.control_frame, text="Greedy Algorithm", variable=self.algo_var, value="Greedy").pack(anchor=tk.W, padx=15, pady=2)
        ttk.Radiobutton(self.control_frame, text="Genetic Algorithm (GA)", variable=self.algo_var, value="GA").pack(anchor=tk.W, padx=15, pady=2)
        ttk.Radiobutton(self.control_frame, text="Memetic Algorithm (MA)", variable=self.algo_var, value="MA").pack(anchor=tk.W, padx=15, pady=2)
        
        self.run_btn = ttk.Button(self.control_frame, text="Run Optimization", command=self.run_optimization)
        self.run_btn.pack(pady=20, fill=tk.X, padx=10)
        
        # مربع النص لعرض النتائج
        self.result_text = tk.Text(self.control_frame, height=18, width=30, state=tk.DISABLED, font=("Consolas", 10))
        self.result_text.pack(pady=10, padx=5, fill=tk.BOTH, expand=True)

        # 2. إطار الخريطة (Map Panel) - يمين
        self.map_frame = ttk.LabelFrame(self.root, text="City Map & Route Visualization")
        self.map_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.fig, self.ax = plt.subplots(figsize=(7, 5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.map_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def _draw_initial_city_map(self, title="City Network Overview"):
        """رسم مواقع المستودع، العملاء، ومحطات الشحن الأساسية."""
        self.ax.clear()
        self.ax.set_title(title, fontsize=12, fontweight='bold')
        
        # zorder تستخدم لتحديد الطبقات (الأكبر يظهر فوق الأصغر) عشان النقط تغطي الخطوط
        self.ax.scatter(self.city.depot.x, self.city.depot.y, c='red', s=150, marker='s', label='Depot', zorder=5)
        self.ax.text(self.city.depot.x, self.city.depot.y + 0.4, "Depot", fontsize=10, fontweight='bold')
        
        for c in self.city.customers:
            self.ax.scatter(c.x, c.y, c='blue', s=60, marker='o', zorder=4)
            # تم إصلاح مشكلة تكرار حرف C
            self.ax.text(c.x, c.y + 0.4, str(c.customer_id), fontsize=9)
            
        for s in self.city.stations:
            self.ax.scatter(s.x, s.y, c='green', s=100, marker='^', label='Station' if s.station_id == 'S1' else "", zorder=4)
            self.ax.text(s.x, s.y + 0.4, str(s.station_id), fontsize=9)
            
        self.ax.grid(True, linestyle='--', alpha=0.5)

    def run_optimization(self):
        """يتم استدعاؤها عند الضغط على زر التشغيل."""
        algo_name = self.algo_var.get()
        
        # 1. تحديث الشاشة لإخبار المستخدم أن الحسابات جارية
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"Running {algo_name}...\nPlease wait.")
        self.result_text.config(state=tk.DISABLED)
        self.run_btn.config(state=tk.DISABLED)
        
        # root.update() تجبر الواجهة على تحديث المربع النصي قبل الدخول في الحسابات الثقيلة
        self.root.update() 

        # 2. تشغيل الخوارزمية المطلوبة
        solution = None
        if algo_name == "Greedy":
            opt = GreedyAlgorithm(self.city)
            solution = opt.solve()
        elif algo_name == "GA":
            opt = GeneticAlgorithm(self.city, pop_size=50, generations=50)
            solution = opt.solve()
        elif algo_name == "MA":
            opt = MemeticAlgorithm(self.city, pop_size=50, generations=50, local_search_rate=0.5)
            solution = opt.solve()

        # 3. عرض النتيجة ورسم المسارات
        self._draw_solution(solution, algo_name)
        self.run_btn.config(state=tk.NORMAL)

    def _draw_solution(self, solution, algo_name):
        """رسم المسارات الناتجة على الخريطة وتحديث مربع النص."""
        
        # رسم الخريطة الأساسية من جديد بمسح القديم
        self._draw_initial_city_map(title=f"Optimization Result: {algo_name}")
        
        # رسم خطوط المسار (Routes)
        for i, route in enumerate(solution.routes):
            if len(route.stops) < 2:
                continue
                
            # جمع إحداثيات X و Y لكل نقطة في المسار
            x_coords = [stop.x for stop in route.stops]
            y_coords = [stop.y for stop in route.stops]
            
            color = self.route_colors[i % len(self.route_colors)]
            
            # plot تقوم برسم خط متصل بين النقاط
            self.ax.plot(x_coords, y_coords, color=color, linewidth=2, linestyle='-', 
                         label=f'Vehicle {route.vehicle.vehicle_id}', zorder=3, alpha=0.7)
                         
        self.ax.legend()
        self.canvas.draw()
        
        # تحديث مربع النتائج النصية
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        
        summary = f"--- {algo_name} Results ---\n\n"
        summary += f"Feasible: {'Yes' if solution.is_feasible else 'No'}\n"
        summary += f"Fitness:  {solution.fitness_score:.2f}\n"
        summary += f"Distance: {solution.total_distance_km:.2f} km\n"
        summary += f"Time:     {solution.total_travel_time_minutes:.2f} min\n"
        summary += f"Energy:   {solution.total_energy_kwh:.2f} kWh\n\n"
        
        if not solution.is_feasible:
            summary += "Violations:\n"
            for v in solution.violations[:2]: # نعرض أول مخالفتين بس عشان المساحة
                summary += f"- {v}\n"
        else:
            summary += "All constraints met! ✅\n"
            
        self.result_text.insert(tk.END, summary)
        self.result_text.config(state=tk.DISABLED)