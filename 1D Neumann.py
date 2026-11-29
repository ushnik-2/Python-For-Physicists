import numpy as np 
import matplotlib.pyplot as plt 
# 1D Neumann Boundary Condition
alpha = 0.05
# L = 1 (not used)
k = 0.4
a,b = 0,50
n = 50 

h =  (b-a)/n
dt = 0.4*h**2/alpha
# k = (alpha*dt)/h**2 

u = np.zeros(n+1)
index = n//2
width = 2
u[a] = 0
u[b] = 0
u[index- width : index+ width + 1] = 100
t = int(n*dt)

for j in range(5*t):
    u_new = u.copy()

    for i in range(0,n+1):
        if (i == 0):
            u_new[0] = u[0] + 2*k*(u[i+1] - u[i])
        elif (i== n):
            u_new[i] = u[i] + 2*k*(u[i-1] - u[i])
        else:
            u_new[i] = u[i] + k*(u[i+1] -2*u[i] + u[i-1])
    u = u_new

print(u)
x = np.linspace(a, b, n + 1)
plt.plot(x, u)
plt.xlabel("x")
plt.ylabel("Temperature")
plt.show()