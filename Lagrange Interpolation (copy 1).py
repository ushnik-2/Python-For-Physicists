import numpy as np
import numpy.polynomial as poly
import matplotlib.pyplot as plt
x=[0,1,2]
y=[1,3,2]
cff1=[1,-1.5,0.5]
cff2=[0,2,-1]
cff3=[0,-.5,.5]
P1=poly.Polynomial(cff1)
P2=poly.Polynomial(cff2)
P3=poly.Polynomial(cff3)
xn=np.arange(-1.0,3.1,0.1)
L=P1+3*P2+2*P3
plt.plot(xn,L(xn),'b',x,y,'ro-')
plt.title("Lagrange Polynomial")
plt.grid()
plt.show()