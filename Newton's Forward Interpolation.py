print("Newton's Forward Interpolation")

x = list(map(float, input("Enter x values: ").split()))
y = list(map(float, input("Enter y values: ").split()))

import numpy as np

def newtonF(x, y, xp):
    n = len(x)
    h = x[1] - x[0]
    t = (xp - x[0]) / h

    s = y[0]    
    term = 1

    for i in range(1, n):
        y = np.diff(y)   # forward difference
        term *= (t - (i - 1)) / i
        s += term * y[0]

    return s

xp = float(input("Enter the value of xp: "))
result = newtonF(x, y, xp)

print("Interpolated value at xp =", xp, "is:", result)