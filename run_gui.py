# run_gui.py
"""
ملف تشغيل واجهة المستخدم لبرنامج EV Fleet Optimization.
"""

import tkinter as tk
from gui.app import EVFleetApp

def main():
    root = tk.Tk()
    app = EVFleetApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()