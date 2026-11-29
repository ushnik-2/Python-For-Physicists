print("Newton Forward Interpolation")
import numpy as np
import matplotlib.pyplot as plt
def newtonF(x,y,xp):
    n=len(x)
    h=(x[1]-x[0])
    t=(xp-x[0])/h
    cff=t
    k=1
    s=y[0]

    for i in range(n,1,-1):
        y=np.diff(y)
        s+=cff*y[0]
        cff*=(t-k)/(k+1)
        k+=1
    return float(s)

x=[5,10,15,20,25,30]
y=[45,123,174,259,364,496]
xint=[7,15,27]
A=[newtonF(x,y,xp) for xp in xint]

print(A)
plt.plot(x,y,'o-')
plt.show()


