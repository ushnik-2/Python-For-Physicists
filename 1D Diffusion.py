#1D Diffusion in Physics
#1D Plot
import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(0,1,101)
u=np.zeros(101)
u[50]=1
for n in range(100):
    for i in range(1,100):
        u[i] += (u[i+1]-2*u[i]+u[i-1])/4

plt.plot(x,u)
plt.xlabel('Along the length of the rod',size=18)
plt.ylabel('Temperature',size=18)
plt.title('1D Diffusion Problem & Temp Profile after some time',size=20)
plt.grid()
plt.show()