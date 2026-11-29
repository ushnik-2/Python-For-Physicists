import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import interp1d

x=np.linspace(0,10,num=11,endpoint=True)
y=np.cos(-x**2/9.0)

f1=interp1d(x,y)
f2=interp1d(x,y,kind='cubic')
xn=np.linspace(0,10,num=41,endpoint=True)

plt.plot(x,y,'o',xn,f1(xn),'-*',xn,f2(xn),'--*')
plt.legend(['data','linear','cubic'],loc='best')

plt.show()

