import numpy as np
import matplotlib.pyplot as plt

def divdiff(x,y):
    n=len(y)
    cff = np.zeros([n,n])
    cff[:,0]=y
    for j in range(1,n):
        for i in range(n-j):
            cff[i][j]=(cff[i+1][j-1]-cff[i][j-1])/(x[i+j]-x[i])
    return cff
def newtonFd(cff,xd,x):
    n=len(xd)-1
    p=cff[n]
    for k in range(1,n+1):
        p=cff[n-k]+(x-xd[n-k])*p
    return p
x=np.array([-5,-1,0,2])
y=np.array([-2,6,1,3])
df=divdiff(x,y)[0,:]
xn=np.arange(-5,2.1,.1)
yn=newtonFd(df,x,xn)

plt.figure(figsize=(6,4))
plt.plot(x,y,'bo')
plt.plot(xn,yn)
plt.show()
