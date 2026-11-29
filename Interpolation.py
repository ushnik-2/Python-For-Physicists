import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate

x=np.arange(0,11)
y=np.exp(-x/3.0)
f=interpolate.interp1d(x,y)

xstart=0
xstop=10
xstep=0.1
xn=np.arange(xstart,xstop,xstep)
yn=f(xn)
plt.plot(x,y,'or',xn,yn,'*b')
plt.axis([0,10,0,1.1])
plt.show()
