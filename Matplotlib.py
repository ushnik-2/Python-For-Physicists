import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(1,2,200)
y1=x**2
y2=x**3
y3=np.log10(x)
y4=np.exp(x)
y5=np.sin(x)
y6=np.cos(x)
y7=np.sinh(x)
y8=np.cosh(x)
y9=(1/np.sin(x))
y6=x**7
'''plt.plot(x,y6)
plt.show()'''
fig,ax=plt.subplots(3,3,figsize=(1,25))
ax[0,0].plot(x,y1)
ax[0,0].set_xlabel('$x$') #space in x axis =??
ax[0,0].set_ylabel('$y1$')
#ax[0,0].legend(loc=(0.9,0.8))
ax[0,1].plot(x,y2)
ax[0,2].plot(x,y3)
ax[1,0].plot(x,y4)
ax[1,1].plot(x,y5)
ax[1,2].plot(x,y6)
ax[2,0].plot(x,y7)
ax[2,1].plot(x,y8)
ax[2,2].plot(x,y9)
plt.savefig("Subplotting.pdf",dpi=300)
plt.show()

#ax.show()