import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation

# Example data (you must replace with your actual solution)
x = np.linspace(0, 10, 200)
V = np.sin(x)
t = np.linspace(0, 10, 100)

# Fake solution structure (replace with your solver output)
class Sol:
    pass

sol = Sol()
sol.t = t
sol.y = np.array([np.sin(x - ti) for ti in t]).T

# Figure
fig = plt.figure()
ax1 = plt.subplot(1,1,1)

ax1.set_xlim(0,10)
ax1.set_ylim(0,6)

title = ax1.set_title('')

line1, = ax1.plot([], [], "k--")
line2, = ax1.plot([], [])

# Initialization
def init():
    line1.set_data(x, V * 0.01)
    return line1,

# Animation function
def animate(i):
    line2.set_data(x, np.abs(sol.y[:, i])**2)
    title.set_text('Time = {0:1.3f}'.format(sol.t[i]))
    return line2,

# Animation
anim = animation.FuncAnimation(
    fig,
    animate,
    init_func=init,
    frames=len(sol.t),
    interval=50,
    blit=True
)

# Save animation
anim.save(
    'sho.mp4',
    fps=15,
    extra_args=['-vcodec', 'libx264'],
    dpi=600
)

plt.show()