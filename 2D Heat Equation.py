import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation
N = 50
time_steps = 100
alpha = 0.1
dx = 1.0 / (N - 1)
dy = dx
r = 0.20       # r < 0.25
dt = r * dx**2 / alpha
def calculate(u):
  for k in range(0, max_iter_time-1, 1):
    for i in range(1, plate_length-1, delta_x):
      for j in range(1, plate_length-1, delta_x):
        u[k + 1, i, j] = gamma * (u[k][i+1][j] + u[k][i-1][j] + u[k][i][j+1] + u[k][i][j-1] - 4*u[k][i][j]) + u[k][i][j]
  
  return u

print("Grid size       :", N, "x", N)
print("Total grid points:", N * N)
print("dx              :", dx)
print("dt              :", dt)
print("Stability factor:", r)


plate_length = 50
max_iter_time = 1000

alpha = 2.0
delta_x = 1

delta_t = (delta_x ** 2)/(4 * alpha)
gamma = (alpha * delta_t) / (delta_x ** 2)

u = np.empty((max_iter_time, plate_length, plate_length))

u_initial = 0.0

u_top = 100.0
u_left = 0.0
u_bottom = 0.0
u_right = 0.0

u.fill(u_initial)

u[:, (plate_length-1):, :] = u_top
u[:, :, :1] = u_left
u[:, :1, 1:] = u_bottom
u[:, :, (plate_length-1):] = u_right

T = np.zeros((N, N))
T_new = np.zeros((N, N))

T[N // 2, N // 2] = 100.0

for n in range(time_steps):

    for i in range(1, N - 1):

        for j in range(1, N - 1):

            T_new[i, j] = T[i, j] + r * (
                T[i + 1, j]
                + T[i - 1, j]
                + T[i, j + 1]
                + T[i, j - 1]
                - 4.0 * T[i, j]
            )

    T_new[:, 0] = 0.0

    T_new[:, -1] = 0.0

    T_new[0, :] = 0.0

    T_new[-1, :] = 0.0

    T[:, :] = T_new[:, :]

print("\nFinal Temperature Matrix (50 x 50):\n")

np.set_printoptions(
    precision=4,
    suppress=True,
    linewidth=200
)

print(T)
print("\nMatrix shape:", T.shape)
print("Total points:", T.size)
print("Centre temperature:", T[N // 2, N // 2])