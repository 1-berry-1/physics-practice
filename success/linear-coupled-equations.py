'''
This file is about linear coupled first order differential equations
It is done!!
'''


import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

print('Welcome to phase space plotter! \n' \
        'Please enter only first order linear differential equations \n' \
        'Enter the equations as you would type them into python! \n' \
        '------')
eq_x = input('Enter first order x derivative equation: ')
eq_y = input('Enter first order y derivative equation: ')



#----------- step 01: define your variables and get the differential expression
x = sp.symbols('x')
y = sp.symbols('y')

x_dot = sp.core.sympify(eq_x)
y_dot = sp.core.sympify(eq_y)

#------------step 02: obtain coefficients of the linear first order DEs
a, b, c, d = x_dot.coeff(x), x_dot.coeff(y), y_dot.coeff(x), y_dot.coeff(y)

#------------step 03: obtain eigenvalues
A = sp.Matrix([[a,b],[c,d]])
eigenvalues_amplitudes = list(A.eigenvals().keys())
vectors = []

#------------step 04: obtain eigenvectors
for i in A.eigenvects():
    vectors.append(i[2][0])
    

#------------step05: obtain general time evolution solution of any point on the phase plane of x and y
t, c1, c2 = sp.symbols('t c1 c2')
sols = []

for i in range(len(vectors)):
    sols.append(sp.exp(eigenvalues_amplitudes[i]*t)*vectors[i])

general_exp = c1*sols[0] + c2*sols[1] # this is a matrix of (x y)

'''
    Plotting the phase space diagram, and its time evolution
    step01: obtain the phase space diagram at t=0
    step02: add in the time evolution part from obtained solution x_t and y_t (the x and the y coordinates respectively)

'''

#---------step01

f = sp.lambdify((x,y), eq_x, 'numpy')
g = sp.lambdify((x,y), eq_y, 'numpy')

a, b = np.arange(-10, 10), np.arange(-10, 10)

X, Y = np.meshgrid(a, b)
U = f(X, Y)
V = g(X, Y)

#---------step02

time_func = sp.lambdify(t, t, 'numpy')
tt = np.linspace(0,2, 1000)
time = time_func(tt) # value of time_func at these points

x_t, y_t = general_exp[0], general_exp[1]
f_x = sp.lambdify((t, c1, c2), x_t, 'numpy')
f_y = sp.lambdify((t, c1, c2), y_t, 'numpy')

c_1, c_2 = [int(i) for i in input('Please enter the scaling factors of the eigenvectors (2): ').split()] # the value of scaling of eigenvectors
x_vals = f_x(tt, c_1, c_2)
y_vals = f_y(tt, c_1, c_2)



fig, ax = plt.subplots()
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)

ax.streamplot(X, Y, U, V)

line, = ax.plot([],[],color='red')



def animate(i):
    line.set_data(x_vals[:i], y_vals[:i])
    return line, 

ani = FuncAnimation(fig, func=animate, frames=len(time), blit=True, interval=30)


plt.show()