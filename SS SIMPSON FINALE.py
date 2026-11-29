import math

# Simpson's 1/3 Rule

a = float(input("Enter the lower limit (in radians): "))
b = float(input("Enter the upper limit (in radians): "))
n = int(input("Number of intervals (must be even): "))

# Check if n is even
if n % 2 != 0:
    print("Error: Number of intervals must be even.")
else:
    h = (b - a) / n

    def f(x):
        return math.exp(x) * math.sin(x)
        #Integration given by Dept.

    I = f(a) + f(b)

    for i in range(1, n):
        x = a + i * h
        if i % 2 == 0:
            I += 2 * f(x)
        else:
            I += 4 * f(x)

    result = I * h / 3.0
    print("The Integration is:", result)