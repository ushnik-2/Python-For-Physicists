import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange
x=[0,1,2]
y=[1,3,2]
f=lagrange(x,y)
xn=np.arange(-1.0,3.1,0.1)
#fig=plt.figure(figsize=(6.4))
plt.plot(xn,f(xn),'b',x,y,'ro-')
plt.xlabel('x')
plt.ylabel('y')
plt.grid()
plt.show()
