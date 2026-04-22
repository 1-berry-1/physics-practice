import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

k = (np.pi)**2

t_span = (0, 20)
theta0_vals = [i for i in np.linspace(-np.pi,np.pi,100)] # theta0, velocty0
omega0_vals = [i for i in np.linspace(-10,10,100)]
U, V = [],[]

def dPdt(t, P):
       theta, S = P
       return [S, -k*np.sin(theta)]


P0 = [theta0_vals[49], omega0_vals[49]]

solution = solve_ivp(fun = dPdt,
            t_span = t_span,
            y0 = P0,
            max_step = 0.01)

time = solution.t
theta_sol = solution.y[0]

ang_vel_wrt_time = solution.y[1]
ang_accl = np.gradient(solution.y[1], time)

'''
This is the code for plotting the vector feild

'''
X, Y = np.meshgrid(theta0_vals, omega0_vals)
U, V = Y, -k*np.sin(X)


fig, ax = plt.subplots()
ax.streamplot(X, Y, U, V)
ax.set_xlim(-np.pi, np.pi)
ax.set_ylim(-10, 10)
ax.set_xlabel('Theta')
ax.set_ylabel('Omega (w)')
ax.set_title('Phase diagram of a non-linear simple pendulum')

line, = ax.plot([],[],'o',color='red')

def animate(frames):
    if abs(theta_sol[frames]) > np.pi:
        line.set_data([(theta_sol[frames] + np.pi) % (2*np.pi) - np.pi],[ang_vel_wrt_time[frames]])
    else:
         line.set_data([theta_sol[frames]],[ang_vel_wrt_time[frames]])
    return line,

ani = FuncAnimation(fig = fig,
                    func=animate,
                    frames = len(time),
                    repeat = True,
                    interval = 3
                    )

plt.show()
