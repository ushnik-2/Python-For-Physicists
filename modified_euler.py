import matplotlib.pyplot as plt

def modified_euler(f, x, y, h):
    k1 = f(x, y)
    y_pred = y + h * k1       # Predictor
    k2 = f(x + h, y_pred)
    y = y + (h/2) * (k1 + k2) # Corrector
    x = x + h
    return x, y

def f(x, y):
    return x - 2*x*y

x, y = 0, 1
h = 0.01
xn = 2

xl = [x]
yl = [y]

while x < xn:
    x, y = modified_euler(f, x, y, h)
    xl.append(x)
    yl.append(y)

plt.plot(xl, yl, label="Modified Euler")
plt.legend()
plt.grid()
plt.show()