import numpy as np
import scipy as sp
from scipy.integrate import odeint
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


th0 = np.pi/4
m0 = np.pi
k = np.pi**4
S0 = (th0, m0)

def dSdt(t, S):
    theta, m = S
    return [m, -k*theta]

t = np.linspace(0,10,1000)


sol_m1 = odeint(dSdt, y0= S0, t=t, tfirst=True)
theta_sol = sol_m1.T[0]

l = 1 # amplitude

y = -l*np.cos(theta_sol)
x = l*np.sin(theta_sol)

# Setup the plot
fig, ax = plt.subplots()
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 0.5)

# initial values
line, = ax.plot([], [], 'o-', lw=2)

def animate(i):
    line.set_data([0, x[i]], [0, y[i]])
    return line,

ani = FuncAnimation(fig, animate, frames=len(t), blit=True, interval=30)

plt.show()
