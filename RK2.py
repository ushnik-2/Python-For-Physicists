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
print("x values:", xsol)
print("y values:", ysol)