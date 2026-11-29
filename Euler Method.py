import numpy as np
import matplotlib.pyplot as plt
#Euler's method 
def Euler(f, x, y):
 y = y + h*f(x, y)
 x = x + h
 return x, y
def f(x, y):
 return x - 2*x*y
x = 0
y = 1
h = 0.01
xl = []
yl = []
while x <= 2.0:
 x, y = Euler(f, x, y)
 
 xl.append(x)
 yl.append(y)
 
plt.plot(xl[::5], yl[::5], 'o')
plt.show()
import numpy as np
X = np.array(xl)
Ysol = 0.5*(1 + np.exp(-X**2))
plt.plot(X,Ysol)
#plt.show()