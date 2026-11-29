#2D Diffusion in Physics
#3D Plot
import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(0,1,101)
t=np.linspace(0,100,101)

u=np.zeros((101,101))
u[50,50]=1
for k in range(100):
    for i in range(1,100):
        for j in range(1,100):
            u[i,j] += (u[i+1,j]+u[i-1,j]+u[i,j+1]+u[i,j-1]-4*u[i,j])/4

x=np.linspace(0,1,101)
y=np.linspace(0,1,101)
fig=plt.figure()
ax=fig.add_subplot(111,projection='3d')
ax.plot_surface(x,y,u,cmap='viridis')
ax.set_xlabel('Along the length of the rod',size=12)
ax.set_ylabel('Along the width of the rod',size=12)
ax.set_zlabel('Temperature',size=12)
ax.set_title('2D Diffusion Problem & Temp Profile after some time',size=16)
plt.show()    #Spraed of heat in a 2D plate after some time #Temp Distribution        
