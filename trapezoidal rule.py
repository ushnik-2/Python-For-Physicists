a=0
b=1
n=1000
h=(b-a)/n
def f(x):
    return x**2
r=sum(f(a+i*h) for i in range(1,n))    
I=h/2*(f(a)+f(b)+2*r)
print("Value of the Integral:",I)