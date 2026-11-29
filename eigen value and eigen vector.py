import numpy as np
import matplotlib.pyplot as plt
r_max= 2
l=0
#l=int(input("Giver value of l which determines s,p,d,f etc orbital"))
n=3000
hcut=197.33
m=510998.95
k=1.44
r=np.linspace(r_max/n,r_max,n-1)
dx = r_max / n
D = (2 * np.eye(n - 1) - np.eye(n - 1, k=1) - np.eye(n - 1, k=-1)) / (dx**2)
T=((hcut)**2/(2*m))*D
def Veff(r):
    centri=((hcut)**2/(2*m*r**2))*l*(l+1)
    coulomb=-k/r
    return (centri+coulomb)
V=np.diag(Veff(r))
H=T+V
E,psi=np.linalg.eigh(H)
print(E[:3])


def normalize(u,r):
    norm=np.trapz(u**2,r)
    return u/np.sqrt(norm)
for i in range(3):
    u=psi[:,i]
    u=normalize(u,r)
    p=np.abs(u**2)
    plt.plot(r,p)
plt.show()







