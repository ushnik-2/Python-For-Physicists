import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

def F(u,x):
    y,z=u
    F1=z
    F2=-y+2*z**2/y
    return [F1,F2]

x=np.linspace(-1,1,50)
y0=1/np.e+(1/np.e)
y1=y0
z1,z2=0.3,0.5
u=[y0,z1]
sol=odeint(F,u,x)
w1=sol[ : ,0][-1]
tol=0.0001
for i in range(1000):
    u=[y0,z2]
    sol=odeint(F,u,x)
    w2=sol[ : ,0][-1]
    if abs(w1-w2)<tol:
        break
    z1,z2=z2,z2+(z2-z1)*(y1-w2)/(w2-w1)
    w1=w2
    
print(z1)
print(z2)
plt.plot(x,sol[ : ,0],'o')
plt.plot(x,1/(np.exp(x)+np.exp(-x)),label='Exact Solution')
plt.legend()
plt.show()