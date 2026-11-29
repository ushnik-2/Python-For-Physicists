import matplotlib.pyplot as plt
import numpy as np

alpha = 0.05
r = 0.20 # m<=0.25
nx,ny = 50,50
h = (1-0)/nx
k = (1-0)/ny

dt = k*h**2/alpha

T = np.zeros((nx+1,ny+1))

T[0,:] = 0
T[-1,:] = 0
T[:,0] = 0
T[:,-1] = 0

T[nx//2,ny//2] = 100

t = int(dt*nx)

for k in range(1000):
    T_new = T.copy()
    for j in range(1,nx):
        for i in range(1,ny):
            T_new[i,j] = T[i,j] + r*(T[i+1,j] + T[i-1,j] + T[i,j+1] + T[i,j-1] - 4*T[i,j])
    T = T_new

print(T)             
x =  np.linspace(0,1,nx+1)
y =  np.linspace(0,1,ny+1)
plt.contourf(x,y,T,cmap = 'hot')
plt.colorbar()
plt.show()