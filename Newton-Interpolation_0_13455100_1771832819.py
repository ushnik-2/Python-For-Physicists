# Newton's interpolation method
import numpy as np
import matplotlib.pyplot as plt
# code to compute divided differences table
def divdiff(x, y):
n = len(y)
cff = np.zeros([n, n])
cff[:,0] = y # the first column is y
for j in range(1,n):
for i in range(n-j):
cff[i][j] = (cff[i+1][j-1] - cff[i][j-1]) / (x[i+j]-x[i])
return cff
# code
def newtonFd(cff, xd, x):
n = len(xd) - 1
p = cff[n]
for k in range(1,n+1):
p = cff[n-k] + (x-xd[n-k])*p
return p
x = np.array([-5, -1, 0, 2])
y = np.array([-2, 6, 1, 3])
# get the divided difference cff
df = divdiff(x, y)[0, :]
# evaluate on new data points
xn = np.arange(-5, 2.1, .1)
yn = newtonFd(df, x, xn)
# plotting
plt.figure(figsize = (6, 4))
plt.plot(x, y, 'bo')
plt.plot(xn, yn)
[<matplotlib.lines.Line2D at 0x73676908c9b0>]