import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(1,10,200)

y1 = np.sin(x)
y2 = np.cos(x)
y3 = x**2
y4 = np.exp(-x)

fig, ax = plt.subplots(2,2,figsize=(10,8))

ax[0,0].plot(x,y1,'-',color='blue',label='sin(x)')
ax[0,0].set_title('Sine Function')
ax[0,0].set_xlabel('x')
ax[0,0].set_ylabel('y')
ax[0,0].legend(loc='lower right')

ax[0,1].plot(x,y2,':',color='red',label='cos(x)')
ax[0,1].set_title('Cosine Function')
ax[0,1].set_xlabel('x')
ax[0,1].set_ylabel('y')
ax[0,1].legend(loc='upper right')

ax[1,0].plot(x,y3,'-',color='green',label='$x^2$')
ax[1,0].set_title('Quadratic Function')
ax[1,0].set_xlabel('x')
ax[1,0].set_ylabel('y')
ax[1,0].legend(loc='lower right')

ax[1,1].plot(x,y4,':',color='purple',label='exp(-x)')
ax[1,1].set_title('Exponential Function')
ax[1,1].set_xlabel('x')
ax[1,1].set_ylabel('y')
ax[1,1].legend(loc='upper right')

plt.tight_layout()
plt.show()