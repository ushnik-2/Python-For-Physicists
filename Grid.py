import matplotlib.pyplot as plt 
import numpy  as np 

u = np.zeros((5,5))
u[0,:] = [0,500,1000,500,0]
u[4,:] = [0,500,1000,500,0]
u[:,0] = [0,1000,2000,1000,0]
u[:,4] = [0,1000,2000,1000,0]

#? u[i][j] = (u[i+1][j] + u[i-1][j] + u[i][j-1] + u[i][j+1])/4

for k in range(1000):
    for i in range(1,4):
        for j in range(1,4):
            u[i][j] = (u[i+1][j] + u[i-1][j] + u[i][j-1] + u[i][j+1])/4
            
print(u)



