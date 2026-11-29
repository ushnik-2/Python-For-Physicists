import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

def F(u,x):
    y,z=u
    F1=z
    F2=-y+2*z**2/y
    return [F1,F2]

x=np.linspace(-1,1,100)
y0=1/np.e+(1/np.e)
y1=y0
z1,z2=0.3,0.5
tol=0.0001

u1=[y0,z1]
sol1=odeint(F,u1,x) 
w1=sol1[:,0][-1]

for i in range(1000):
    u2=[y0,z2]
    sol2=odeint(F,u2,x)
    w2=sol2[:,0][-1]
    if abs(w2-y1)<tol: ##Check against target boundary value y1
        break
    z1,z2=z2,z2+(z2-z1)*(y1-w2)/(w2-w1)
    w1=w2
print(z2)
plt.plot(x,sol1[:,0],label='z1=0.3')
plt.plot(x,sol2[:,0],label='z2=%.4f'%z2)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Shooting Method for Boundary Value Problem')
plt.legend()
plt.grid()  
plt.show()