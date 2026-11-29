import numpy as np 
from scipy.integrate import quad
import matplotlib.pyplot as plt 

l = int(input("give the value for the s,p,d,f for 0,1,2,3 respectively :"))
n = 3000
hbar = 197.33    #?  hcut*c 
k = 1.44         #?  e**2/(4*pai*epcilon)
m = 510998.95    #?  m_e*c**2
r0 = 0.053       #?  bohr radius 
rmax = 2
rmin = 0
dr = (rmax-rmin)/n


r = np.linspace(dr,rmax-dr,n-1)
D = (2*np.eye(n-1) - np.eye(n-1,k=1) - np.eye(n-1,k=-1))


T = ((hbar**2)/(2*m*dr**2))*D    #? kinetic Energy 
def veff(r):
    centre = ((hbar**2)/(2*m*r**2))*(l*(l+1))
    vol = -k/r   #Coulomb Potential
    return centre + vol  #Effective potential
V = np.diag(veff(r))

H = T + V 

#? Finding the Eigenvector

E,phi = np.linalg.eigh(H)
print(E[:3])
# print(T)
# print(V)

#? Finding the EIigenvector 

def normalized(u,r):
    norm = np.trapezoid(u**2,r)
    return u/np.sqrt(norm)

for i in range(3):
    u = phi[:,i] 
    u = normalized(u,r)
    p = np.abs(u**2)
    plt.plot(r,p)
plt.show()