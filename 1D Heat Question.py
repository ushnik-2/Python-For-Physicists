#A metal rod of length $L = 1.0\text{ m}$ with thermal diffusivity $\alpha = 0.01\text{ m}^2/\text{s}$ has an initial temperature distribution $u(x,0) = \sin(\pi x)$. Both ends of the rod are kept at $0^\circ\text{C}$.
# 1-D Heat Equation
import numpy as np
import matplotlib.pyplot as plt
alpha = 0.01                #thermal diffusivity $\alpha$
L = 1.0
k=0.4
T_final = 0.5               #Total Simulation TIme  
nx = 50                     #Total Grid Points
dx = L / (nx - 1)           #Spacing B/W two points
dt = k * dx**2 / alpha      #Del x
r=alpha * dt / dx**2
nt = int(T_final / dt)      #Total Number of Time Steps
x = np.linspace(0, L, nx)   #Creates 50 evenly spaced position coordinates from 0 to 1.0.
u = np.sin(np.pi * x)       
u_new = np.copy(u)
for n in range(nt):
    for i in range(1, nx - 1):
        u_new[i] = u[i] + r * (u[i+1] - 2*u[i] + u[i-1])
    u_new[0] = 0.0          #Dirichlet boundary conditions, keeping both ends of the rod fixed at temperature
    u_new[-1] = 0.0
    u[:] = u_new            #Copies all values from u_new back into u in-place to prepare for the next time step.
plt.plot(x, u, label="Temperature at t=0.5")
plt.xlabel("Position x")
plt.ylabel("Temperature u")
plt.title("1D Heat Conduction")
plt.legend()
plt.show()