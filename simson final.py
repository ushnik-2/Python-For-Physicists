# Approximate e^x using Taylor series
def exp_taylor(x, terms=10):
    result = 1.0
    term = 1.0
    for i in range(1, terms):
        term *= x / i
        result += term
    return result

# Approximate sin(x) using Taylor series
def sin_taylor(x, terms=10):
    result = 0.0
    sign = 1
    power = x
    fact = 1
    for i in range(1, 2*terms, 2):
        term = power / fact
        result += sign * term
        sign *= -1
        power *= x * x
        fact *= (i+1) * (i+2)
    return result

def f(x):
    return exp_taylor(x) * sin_taylor(x)

def simpsons_rule(a, b, n):
    if n % 2 != 0:
        return "n must be even"
    h = (b - a) / n
    total = f(a) + f(b)

    for i in range(1, n):
        x = a + i * h
        if i % 2 == 0:
            total += 2 * f(x)
        else:
            total += 4 * f(x)

    return (h / 3) * total

# Apply Simpson's Rule
a = 0.0
b = 3.14157  # Approximation of pi
n = 10       # Even interval count
result = simpsons_rule(a, b, n)
print("Integral using Simpson's 1/3 Rule:", round(result, 6))