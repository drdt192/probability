import random
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import statistics as stats

####GUI SETUP####
root = tk.Tk()
root.title("CentralLimitSimulator")
root.geometry("900x600")

options_frame = tk.Frame(root, width=300)
options_frame.pack(side="left", fill="y", padx=10, pady=10)

visual_frame = tk.Frame(root)
visual_frame.pack(side="right", fill="both", padx=10, pady=10)

plot_frame = tk.Frame(visual_frame)
plot_frame.pack(fill="both", expand=True)

fig, ax = plt.subplots()
ax.set_title("Central Limit Simulator")

#tk and matplotlib crossover code
canvas = FigureCanvasTkAgg(fig, master=plot_frame)
canvas_widget = canvas.get_tk_widget()
canvas_widget.pack(fill='both', expand=True)


####LOGIC####
sample_dataset = []

def add_data():
    data = random.randint(1, 10)
    sample_dataset.append(data)
    ax.clear()
    ax.set_title("Central Limit Simulator")
    ax.hist(x=sample_dataset, edgecolor="black", bins=len(set(sample_dataset)))
    #ax.set_ylim(0, stats.mode(sample_dataset))
    canvas.draw_idle()
    print(sample_dataset)





















add_button = tk.Button(options_frame, text="Add Random Data", command=add_data)
add_button.pack(padx=5)

#to make sure ts closes
def on_closing():
    root.destroy()
    root.quit()
root.protocol("WM_DELETE_WINDOW", on_closing)

#OPEN GUI
root.mainloop()