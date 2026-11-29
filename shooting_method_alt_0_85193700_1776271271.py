import numpy as np
#from scipy.integrate import solve_ivp
from scipy.integrate import odeint
#from scipy.optimize import fsolve
import matplotlib.pyplot as plt
import numpy as np
#from scipy.integrate import solve_ivp
from scipy.integrate import odeint
#from scipy.optimize import fsolve
import matplotlib.pyplot as plt
def F(u,t):
y, z = u
dydt = z
d2ydt2 = -g
return [dydt, d2ydt2]
tol = 0.0001
g = 9.8
y0 = 0
y1 = 50
z1, z2 = 25, 40
t=np.linspace(0, 5, 100)
u = [y0, z1]
sol = odeint(F, u, t)
w1 = sol[:, 0][-1]
#print(w1)
#u = [y0, z2]
#sol = odeint(F, u, t)
#w2 = sol[:, 0][-1]
#print(w2)
for i in range(1000):
u = [y0, z2]
sol = odeint(F, u, t)
w2 = sol[:, 0][-1]
if abs(w1-w2) < tol:
break
z1, z2 = z2, z2 + (z2 - z1)*(y1 - w2)/(w2 - w1)
w1 = w2
#print(z2)
plt.figure(figsize = (5, 4))
plt.plot(t, sol[:, 0])
plt.plot(5, 50, 'ro')
plt.xlabel('time (s)')
plt.ylabel('altitude (m)')