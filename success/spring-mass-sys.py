import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#---------------SPRING MASS SYSTEM------------------------------
m = 1
k = 2
d = 0.1

t = np.linspace(0,40, 1000)
w_d = np.sqrt((4*m*k - d**2)/(4*m**2))
x = np.exp(-d/(2*m)*t)*np.cos(w_d*t)

fig, ax = plt.subplots(1,2)

animate_bob, = ax[0].plot([], [], 'o', markersize=10, color='red')
trail_line, = ax[0].plot([], [], '-', color='blue')
animate_plot, = ax[1].plot([], [], '-', color='red')

trail_length = 20 #frames


ax[0].grid(True)
ax[0].set_xlim([-2, 2])
ax[0].set_ylim(-2, 2)

ax[1].grid(True)
ax[1].set_xlim([min(t), max(t)])
ax[1].set_ylim(-5, 5)

def update(frame):
    start = max(0, frame-trail_length)
    trail_x = x[start:frame]
    trail_y = np.zeros_like(trail_x)

    trail_line.set_data(trail_x, trail_y)

    animate_bob.set_data([x[frame]], [0])

    animate_plot.set_data(t[:frame], x[:frame])
    
    return animate_bob, trail_line, animate_plot,

animate = FuncAnimation(
    fig = fig,
    func = update,
    frames = len(t),
    interval = 1
)

plt.show()