import matplotlib.pyplot as plt 
import numpy as np 

#!   QUESTION : d^2 Y/dt^2 = -10 where y(0) = 0, y(5) = 20 

n = 10
h = (5-0) / n
t = np.linspace(0,5,11)

A = np.zeros((n+1,n+1))
A[0,0] = 1
A[n,n] = 1
for i in range(1,n):
    A[i,i-1] = 1
    A[i,i] = -2
    A[i,i+1] = 1

b = np.zeros(n+1)
b[1:-1] = -10*h**2
b[-1] = 20

y_num = np.linalg.solve(A,b)

y_ana = -5*t**2 + 29*t

plt.figure(figsize=(10,8))
plt.plot(t, y_num, 'bo-',label = 'numerical')
plt.plot(t, y_ana, 'r--',label = 'analytical : y -5t**2 + 29t')
plt.xlabel('time (s)')
plt.ylabel('altitude (m)')
plt.title('numerical vs analytical')
plt.legend()
plt.grid(True , alpha = 0.5)
plt.show()