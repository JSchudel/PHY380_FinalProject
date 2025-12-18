"""
PHY 380 Final Project
2-D Laplace
12/8/2025
Jeryl Schudel
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d
   
def Laplace(arr, dh):
    newarr = np.array(arr)
    for i in range(1,arr.shape[0]-1):
        for j in range(1,arr.shape[1]-1):
            newarr[i,j] = np.sum((arr[i+1,j] + arr[i-1,j] + arr[i,j+1] + arr[i,j-1]))/4
        
    return newarr
        
h = 0.05
Vmax = 1
tol = 0.001

a = int(1)
b = int(1)

x = np.arange(int(-1*a), a, h)
y = np.arange(int(-1*b), b, h)

X, Y = np.meshgrid(x, y)

V = np.zeros((len(x), len(y))) 
"""
V[:,0] = V[:,0] + Vmax
V[:,0] = V[:,0] + ((np.cos((np.pi*x)/a))*(np.cos((np.pi*x)/a)))
V[:,-1] = V[:,-1] - ((np.sin((np.pi*x)/a))*(np.sin((np.pi*x)/a)))
"""
for j in range(int(len(y)/4), int(3*len(y)/4)):
    V[j, int(len(x)/3)] = V[j, int(len(x)/3)] + Vmax
    V[j, int(2*len(x)/3)] = V[j, int(2*len(x)/3)] - Vmax
    
#breakpoint()
n = 0
while n < 10000:
    Vnew = Laplace(V, h)
    if np.max(Vnew - V) < tol:
        break 
    V = Vnew
    n += 1

ax = plt.figure().add_subplot(projection='3d')

ax.contour3D(X, Y, V, levels=30, alpha=0.7)    
cont = ax.contourf(X,Y,V, zdir='z', offset=-np.max(V)-0.005, levels=20)
ax.set(xlim=(-a, a), ylim=(-b, b), zlim=(-np.max(V)-0.005, np.max(V)+0.005),
       xlabel='X', ylabel='Y', zlabel='Voltage')
ax.set_zticklabels([])
mycb = plt.colorbar(cont,label="Voltage in a Grounded Box (V)", pad=0.2)
plt.show()
