import numpy as np
import numpy.polynomial.polynomial as poly
import matplotlib.pyplot as plt
x = [0, 1, 2]
y = [1, 3, 2]
cff1 = [1,-1.5,.5] # compute these analytically (also compute these 
using codes)
cff2 = [0, 2,-1]
cff3 = [0,-.5,.5]
# get the polynomial function
P1 = poly.Polynomial(cff1)
P2 = poly.Polynomial(cff2)
P3 = poly.Polynomial(cff3)
xn = np.arange(-1.0, 3.1, 0.1)
#PLOTs of Lagrange's polynomials
#fig = plt.figure(figsize = (10,8))
#plt.plot(x_new, P1(x_new), 'b', label = 'P1')
#plt.plot(x_new, P2(x_new), 'r', label = 'P2')
#plt.plot(x_new, P3(x_new), 'g', label = 'P3')
L = P1 + 3*P2 + 2*P3
fig = plt.figure(figsize = (6,4))
plt.plot(xn, L(xn), 'b', x, y, 'ro')
plt.title('Lagrange Polynomial')
plt.grid()
plt.xlabel('x')
plt.ylabel('y')
plt.show()
# Lagrange's interpolation using Scipy command
from scipy.interpolate import lagrange
f = lagrange(x, y)
fig = plt.figure(figsize = (6,4))
plt.plot(xn, f(xn), 'b', x, y, 'ro')
plt.title('Lagrange Polynomial')
plt.grid()
plt.xlabel('x')
plt.ylabel('y')
plt.show()