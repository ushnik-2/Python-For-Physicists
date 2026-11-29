x0=int(input())
def f(x):
    return x**2-4*x+3
def df(x):
    return 2*x-4
tol=1e-6
iter=0
xn=x0-(f(x0) / df(x0))
while abs(xn-x0)>tol:
    x0=xn  
    xn=x0-(f(x0) / df(x0))
    iter=iter+1
print("the integration is:",x0)    