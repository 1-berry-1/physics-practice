'''
This code will deal with the non linear equation that arises when a simple pendulum 
is not approximated for small angles 

This code also explores how linearisation of the pendulum breaks the physics of the actual motion
'''

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

k = (2*np.pi)**2

def dPdt(t, P):
    '''
    The non-linear pendulum
    '''
    theta, S = P
    return [S, -k*np.sin(theta)]

def dRdt(t, R):
    '''
    The approximated small angle pendulum
    '''
    theta, S = R
    return [S, -k*theta]

t_span = (0, 20)
P0 = [np.pi - 0.1, 0] # theta0, velocty0

solution1 = solve_ivp(fun = dPdt,
          t_span = t_span,
          y0 = P0,
          max_step = 0.01)

solution2 = solve_ivp(fun = dRdt,
                      t_span = t_span,
                      y0 = P0,
                      max_step = 0.01)

theta1 = solution1.y[0]
time1 = solution1.t

theta2 = solution2.y[0]
time2 = solution2.t


fig, ax = plt.subplots()
line1, = ax.plot([],[],'-',color='blue')
bob1, = ax.plot([],[],'o',color='red', label='non-linear') 

line2, = ax.plot([],[],'-',color='red')
bob2, = ax.plot([],[],'o',color='blue', label='linear')

ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)

def animate(frame):
    line1.set_data([0,1*np.sin(theta1[frame])], [0, -1*np.cos(theta1[frame])])
    bob1.set_data([1*np.sin(theta1[frame])], [-1*np.cos(theta1[frame])])

    line2.set_data([0,1*np.sin(theta2[frame])], [0, -1*np.cos(theta2[frame])])
    bob2.set_data([1*np.sin(theta2[frame])], [-1*np.cos(theta2[frame])])
    return bob1, line1, bob2, line2, 

ani = FuncAnimation(fig = fig,
                        func = animate, 
                        
                        frames=len(theta1),
                        blit = True,
                        interval = 30)

ax.legend()
plt.show()