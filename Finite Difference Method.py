#Finite Difference Method for BVP
import numpy as np
import matplotlib.pyplot as plt
from numpy.linalg import norm
x,h = np.linspace(0,np.pi/2,101,retstep=True)
h2=h**2
y=np.zeros(101)
y[0],y[100]=0,0
err=100

while err >=1e-05:
    y0=y.copy()
    for k in range(1,100):
        y[k]=(y[k+1]+y[k-1]-h2)/(2-h2)
    err=norm(y-y0)

plt.plot(x,y,'o')
y_exact=1-np.sin(x)-np.cos(x)
plt.plot(x,y_exact)
plt.show()