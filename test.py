
import tkinter as tk
import numpy as np
import matplotlib
import networkx as nx
from PIL import Image

print("EV Fleet Project Setup")
print("----------------------")

print("Python GUI: Ready")
print("NumPy:", np.__version__)
print("Matplotlib:", matplotlib.__version__)
print("NetworkX:", nx.__version__)

# Test Tkinter
root = tk.Tk()
root.title("EV Fleet - Setup Test")
root.geometry("450x200")

label = tk.Label(
    root,
    text="EV Fleet Optimization\nEnvironment is Ready!",
    font=("Arial", 16)
)
label.pack(expand=True)

root.mainloop()
