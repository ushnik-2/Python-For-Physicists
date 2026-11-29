import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

def NewtonF(x,y,xp):
   n=len(x)
   h=x[1]-x[0]
   t=xp-x[0]/h
   cff = t
   k= 1
   s=y[0]
   
   for i in range(n,1,-1):
       y=np.diff(y)
       s=s+cff*y[0]
       cff=cff*(t-k)/(k+1)
       k=k+1
   return float(s)
x=list(map(float,input("Enter the value of x:").split()))      
y=list(map(float,input("Enter the value of y:").split()))
#x=[5,10,15]
#y=[45,123,174]
xint=list(map(float,input("Enter the value of xp:").split()))
result=[NewtonF(x,y,xp) for xp in xint]
print(result)
plt.plot(x,y,'o-')
plt.show()