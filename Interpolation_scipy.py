import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import interp1d

x=np.linspace(0,10,num=11,endpoint=True)
y=np.cos(-x**2/9.0)
plt.plot(x,y,'o-')
plt.show()
