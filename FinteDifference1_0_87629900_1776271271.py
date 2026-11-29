import numpy as np
import matplotlib.pyplot as plt
n=10
h = (np.pi/2-0)/ n
X = np.linspace(0, np.pi/2, n+1)
A = np.zeros((n+1, n+1))
A[0, 0] = 1
A[n, n] = -2+4*h**2
A[n, n-1] = 2
for i in range(1, n):
A[i, i-1] = 1
A[i, i] = -2+4*h**2
A[i, i+1] = 1
B = np.zeros(n+1)
for i in range(1, n+1):
B[i] = 4*h**2*X[i]
Y = np.linalg.solve(A, B)
plt.figure(figsize = (4,3))
plt.plot(X,Y)
#plt.yscale('log')
plt.xlabel('N grid points')
plt.ylabel('Y values')
plt.show()