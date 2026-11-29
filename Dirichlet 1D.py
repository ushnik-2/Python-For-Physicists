import numpy as np
import matplotlib.pyplot as plt

# Parameters
L = 1.0
alpha = 0.01
N = 101
dx = L / (N - 1)

r = 0.4
dt = r * dx**2 / alpha

t_max = 0.5
steps = int(t_max / dt)

x = np.linspace(0, L, N)

# Initial temperature distribution
T = 100 * np.sin(np.pi * x / L)

# Fixed boundary temperatures
T[0] = 0
T[-1] = 0

# Time evolution using FOR LOOP
for n in range(steps):

    T_new = T.copy()

    for i in range(1, N-1):
        T_new[i] = T[i] + r * (
            T[i+1] - 2*T[i] + T[i-1]
        )

    # Dirichlet boundary conditions
    T_new[0] = 0
    T_new[-1] = 0

    T = T_new

# Plot
plt.plot(x, T, label="Final Temperature")
plt.xlabel("Position (m)")
plt.ylabel("Temperature")
plt.title("1D Heat Equation - Dirichlet (Loop)")
plt.grid()
plt.legend()
plt.show()