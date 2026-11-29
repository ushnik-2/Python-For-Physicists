import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv  # Bessel function of the first kind
# Ushnik #Soumya Sadhukhan Sir 2025 2nd Sem 
# Define parameters
order = 0  # You can change this to any order (e.g., 1, 2, etc.)
x = np.linspace(0, 20, 500)  # Range of x values

# Compute Bessel function values
y = jv(order, x)

# Plotting
plt.figure(figsize=(8, 5))
plt.plot(x, y, label=f'J_{order}(x)', color='blue')
plt.title(f'Bessel Function of the First Kind J_{order}(x)')
plt.xlabel('x')
plt.ylabel(f'J_{order}(x)')
plt.grid(True)
plt.legend()
plt.show()
