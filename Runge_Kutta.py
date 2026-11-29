#RK2 Method
def RK2(f, x0, y0):
 
 xval = [x0]
 yval = [y0]
 curx = x0
 cury = y0
 n = 100
 h = 0.1
 
 for i in range(n):
 
 k1 = h * f(curx, cury) #calculate k1
 k2 = h * f(curx + h / 2, cury + k1 / 2) # Calculate k2 
(midpoint approximation)
 
 cury = cury + k2
 curx = curx + h
 xval.append(curx)
 yval.append(cury)
 return xval, yval
# Example usage:
# Solve dy/dx = x + y with initial condition y(0) = 1
def func1(x, y):
 return x + y
initx = 0.0
inity = 1.0
xsol, ysol = RK2(func1, initx, inity)
#print("x values:", xsol)
#print("y values:", ysol)
#RK4 Method
def RK4(f, x0, y0):
 
 xval = [x0]
 yval = [y0]
 curx = x0
 cury = y0
 n = 10
 h = 0.1
 
 for i in range(n):
 
 k1 = h * f(curx, cury) #calculate k1
 k2 = h * f(curx + h / 2, cury + k1 / 2) # Calculate k2 
 kp = h * f(curx + h, cury + k1)
 k3 = h * f(curx + h, cury + kp) #calculate k3
 
 
 cury = cury + (k1 + 4 * k2 + k3) / 6.0
 curx = curx + h
 xval.append(curx)
 yval.append(cury)
 
 return list(zip(xval, yval))
# Example usage:
# Solve dy/dx = -2 x y with initial condition y(0) = 1
def func2(x, y):
 return -2*x*y
inix = 0.0
iniy = 1.0
solXY = RK4(func2, inix, iniy)
#print("x values:", solXY[0])
#print("y values:", solXY[1])
for x, y in solXY:
 print(f"x = {x:.2f}, y = {y:.6f}")
x = 0.00, y = 1.000000
x = 0.10, y = 0.990067
x = 0.20, y = 0.960821
x = 0.30, y = 0.913974
x = 0.40, y = 0.852192
x = 0.50, y = 0.778847
x = 0.60, y = 0.697712
x = 0.70, y = 0.612643
x = 0.80, y = 0.527283
x = 0.90, y = 0.444817
x = 1.00, y = 0.367805
import matplotlib.pyplot as plt
def f1(x,y,z):
 return z
def f2(x,y,z):
    return -a*z-b*y
a=-4
b=3
x,y,z=0,3,2
h=0.1
n=100
X=[x]
Y=[y]
for i in range(n):
 y = y + h*f1(x,y,z)
 z = z + h*f2(x,y,z)
 x = x + h
 
 X.append(x)
 Y.append(y)
plt.plot(X,Y)
plt.show()