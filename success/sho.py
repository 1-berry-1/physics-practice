import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


    # Differentiating function
def dSdtheta(t, S):
    theta, m = S
    return [m, -k*theta]


    # Define constants

time_period = 1.5
k = 4*(np.pi**2)/(time_period**2) # sqrt(k) = 2pi/timeperiod

theta_0 = 0  # maximum displacement
m_0 = np.pi   #maximum velocity
S_0 = [theta_0, m_0]

    # Solve for S and theta
t = np.linspace(0,3.5,100)

sol = odeint(dSdtheta, y0=S_0, t=t, tfirst=True)

theta_sol = sol.T[0]
m_sol = sol.T[1]


    ## Plot the solution
'''
plt.plot(t, theta_sol, label= 'displacement')
plt.plot(t, m_sol, label='velocity')
plt.xlabel('Time(s)')
plt.grid(True)
plt.legend()

plt.show()
'''

    # Animate the pendulum
figure, ax = plt.subplots()

ax.set_xlim(0,3.5)
ax.set_ylim(-1,1)

animated_plot, = ax.plot([], [])

def animation_function(frame):
    animated_plot.set_data(t[:frame], theta_sol[:frame])
    return animated_plot,

animation = FuncAnimation(figure, func= animation_function, frames=len(t), interval=10)
plt.show()