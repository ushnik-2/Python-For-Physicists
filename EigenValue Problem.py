#EigenValue Problem
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import bisect
from scipy.integrate import odeint

#Define Fn for derivative
def f(u,x,lambd):
    y,z=u
    F1=z
    F2=-3*z-(2+lambd)*y
    return [F1,F2]

#Fn for Shooting:
def shoot(lamd):
    sol=odeint(f,u,x,args=(lamd,))
    return sol[ : ,0][-1]
#Initial Value,domain Soln,Domain of Parameters
u=[0,0.001]
x=np.linspace(0,1,1001)
lambd=np.linspace(0,100,1001)

shoot= np.vectorize(shoot)
hits=shoot(lambd)
#Find EigenValues
eigenvalues=[]
for i in range(len(hits)-1):        
    if hits[i]*hits[i+1]<0:
        eigenvalues.append(bisect(shoot,lambd[i],lambd[i+1]))
print('Eigenvalues:',eigenvalues)   

plt.plot(lambd,hits)
plt.axhline(0,color='k',ls='--')
plt.xlabel('Eigenvalue Parameter')
plt.ylabel('Shooting Function')
plt.title('Shooting Method for Eigenvalue Problem')
plt.grid()  
plt.show()

