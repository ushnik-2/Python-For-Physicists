import numpy as np
import matplotlib.pyplot as plt

def Euler(f, x, y, h):
    y = y + h * f(x, y)
    x = x + h
    return x, y

def f(x, y):
    return x - 2*x*y

# Initial conditions
x = 0
y = 1
h = 0.01
xn = 2.0

xl = [x]
yl = [y]

# Number of steps
n = int((xn - x)/h)

for i in range(n):
    x, y = Euler(f, x, y, h)
    xl.append(x)
    yl.append(y)

plt.plot(xl, yl, label="Euler Approximation")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid()
plt.show()