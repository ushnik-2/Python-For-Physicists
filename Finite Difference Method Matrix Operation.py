#Finite Difference Method Matrix Operation.py
#AY=b Solve
import numpy as np
import matplotlib.pyplot as plt
n=51
t,h=np.linspace(0,10,n,retstep=True)
#Construct Matrix A
A=np.zeros((n,n))
for i in range(1,n-1):
    A[i][i-1]=1
    A[i][i]=-2
    A[i][i+1]=1
A[0][0]=1
A[-1][-1]=1

#Construct Matrix b:
b=np.zeros(n)
b[1:-1]=-9.8*h**2
b[-1]=50

#Solve The Linear Eqn:
y=np.linalg.solve(A,b)

plt.plot(t,y,lw=2)
plt.plot(10,50,'o')
plt.xlabel('Time',fontsize=18)
plt.ylabel('Height',fontsize=18)
plt.xlim(0,11)
plt.ylim(0,155)
plt.show()