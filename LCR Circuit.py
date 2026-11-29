import matplotlib.pyplot as plt
import numpy as np

# Experimental data
f = np.array([0.65, 0.90, 1.20, 1.49, 2.00, 2.25, 2.79, 2.90,
              3.05, 3.16, 3.33, 3.85, 4.00, 4.30, 4.67, 5.10]) * 1000  # Hz
i = [1.1, 1.5, 2.0, 3.9, 4.9, 6.7, 15.1, 18.2, 18.8, 17.5, 14.4, 8.2, 7.3, 5.9, 4.7, 3.8]  # mA

# Constants
Vrms = 2  # Volts
R = 100   # Ohms
C = 1e-7  # Farads
L = 25e-3 # Henrys

# Frequency range for theoretical calculation
x = np.linspace(500, 6000, 500)

# Theoretical current calculation
y = Vrms / np.sqrt(R**2 + (2*np.pi*x*L - 1/(2*np.pi*x*C))**2)
y *= 1000  # Convert to mA

# Resonance information
I0 = round(np.max(y), 2)
index = np.argmax(y)
f0 = round(x[index], 2)

print("Resonance frequency = ", f0, "Hz")
print("Maximum Current = ", I0, "mA")

# Half-power frequency calculations
I_half = I0 / np.sqrt(2)

# Split left and right sides around resonance
left_y = y[:index]
left_x = x[:index]
right_y = y[index:]
right_x = x[index:]

ind1 = np.argmin(np.abs(left_y - I_half))
f1 = left_x[ind1]

ind2 = np.argmin(np.abs(right_y - I_half))
f2 = right_x[ind2]

Q = round(f0 / (f2 - f1), 2)

print("Quality factor = ", Q)

# Plotting
plt.plot(f, i, marker='o', label='Experimental')
plt.plot(x, y, label='Theoretical')
plt.title("Current v/s Frequency in LCR Circuit")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Current (mA)")
plt.axhline(y=0, color='black', linestyle='--')
plt.axvline(x=0, color='black', linestyle='--')
plt.axhline(y=I_half, color='green', linestyle='--', label='I₀/√2')
plt.axvline(x=f1, color='red', linestyle='--', label='Half-power frequencies')
plt.axvline(x=f2, color='red', linestyle='--')
plt.legend()
plt.grid(True)
plt.show()
