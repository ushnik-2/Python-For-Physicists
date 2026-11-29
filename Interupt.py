import matplotlib.pyplot as plt
import numpy as np

x=[1,2,3,4,5]
y=[3,2,0,1,3]

xn=2.5
yn=np.interp(xn,x,y)
print(yn)
plt.plot(x,y,'o-')
plt.show()
