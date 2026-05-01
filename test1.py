import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

# random distance
N = 100000
r0 = 5
sigma = 0.4

r = np.random.normal(r0, sigma, N)
F = 1 / r**2

fig, ax = plt.subplots(figsize=(7,5))

def update(frame):
    ax.clear()
    
    t = frame/100
    y = (1-t)*r + t*F
    
    ax.hist(y, bins=80, edgecolor="black")
    ax.set_xlabel("Value")
    ax.set_ylabel("Count")
    ax.grid()
    
    if frame == 0:
        ax.set_title("Initial Gaussian distribution of distance r")
    elif frame == 99:
        ax.set_title("Final distribution of force F = 1/r²")
    else:
        ax.set_title("Transformation r → F = 1/r²")

ani = FuncAnimation(fig, update, frames=100, interval=60)

# Save animation as GIF
ani.save("nonlinear_transformation.gif", writer="pillow", fps=20)

# Save last frame as PNG (for LaTeX)
update(99)
plt.savefig("nonlinear_transformation.png", dpi=300)

print("Saved in:", os.getcwd())

plt.show()