#Source of the heat is placed at the centre of the Sphere
#Heat is flowing radically outwards from the centre of the spherical shell
#Temperature Distribution in Spherical Shell
import numpy as np
import matplotlib.pyplot as plt
# Constants
theta1 = 5
theta2 = 10
r1 = 1
r2 = 2

# Radius values
r = np.linspace(r1, r2, 300)

#Equation Temperature distribution
#Formula
theta_r = ((theta2 - theta1) / (1 - r2/r1)) * (1 - r2/r) + theta1

#MainCodePlot
plt.plot(r, theta_r, label=r'$\theta(r)$', color='blue')
plt.xlabel('Radius r')
plt.ylabel('Temperature θ(r) [°C]')
plt.title('Temperature Distribution in Spherical Shell')
plt.grid(True)
plt.legend()
plt.show()
