"""
PHY 380 Final Project
3-D Laplace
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
            for k in range(1, arr.shape[2]-1):
                newarr[i,j,k] = np.sum((arr[i+1,j,k] + arr[i-1,j,k] + arr[i,j+1,k] + arr[i,j-1,k] + arr[i,j,k+1] + arr[i,j,k-1]))/6
        
    return newarr
        
h = 0.05
Vmax = 1
tol = 0.001

a = int(1)
b = int(1)
c = int(1)

x = np.arange(int(-1*a), a, h)
y = np.arange(int(-1*b), b, h)
z = np.arange(int(-1*c), c, h)

X, Y, Z = np.meshgrid(x, y, z)

V = np.zeros((len(x), len(y), len(z))) 

#V[:,0,:] = V[:,0,:] + Vmax

V[:,0,:] = V[:,0,:] + ((np.cos((np.pi*x)/a))*(np.cos((np.pi*x)/a)))
V[:,-1,:] = V[:,-1,:] - ((np.sin((np.pi*x)/a))*(np.sin((np.pi*x)/a)))

"""
for j in range(int(len(y)/4), int(3*len(y)/4)):
    V[j, int(len(x)/3)] = V[j, int(len(x)/3)] + Vmax
    V[j, int(2*len(x)/3)] = V[j, int(2*len(x)/3)] - Vmax
"""    
#breakpoint()
n = 0
while n < 10000:
    Vnew = Laplace(V, h)
    if np.max(Vnew - V) < tol:
        break 
    V = Vnew
    n += 1


kw = {
    'vmin': V.min(),
    'vmax': V.max(),
    'levels': np.linspace(V.min(), V.max(), 30),
}

fig = plt.figure(figsize=(5, 4))
ax = fig.add_subplot(111, projection='3d')

_ = ax.contourf(
    X[:, :, 0], Y[:, :, 0], V[:, :, 0],
    zdir='z', offset=Z.max(), **kw
)
_ = ax.contourf(
    X[0, :, :], V[0, :, :], Z[0, :, :],
    zdir='y', offset=Y.min(), **kw
)
C = ax.contourf(
    V[:, -1, :], Y[:, -1, :], Z[:, -1, :],
    zdir='x', offset=X.max(), **kw
)

xmin, xmax = X.min(), X.max()
ymin, ymax = Y.min(), Y.max()
zmin, zmax = Z.min(), Z.max()
ax.set(xlim=[xmin, xmax], ylim=[ymin, ymax], zlim=[zmin, zmax])

edges_kw = dict(color='0.4', linewidth=1, zorder=1e3)
ax.plot([xmax, xmax], [ymin, ymax], 0, **edges_kw)
ax.plot([xmin, xmax], [ymin, ymin], 0, **edges_kw)
ax.plot([xmax, xmax], [ymin, ymin], [zmin, zmax], **edges_kw)

ax.set(
    xlabel='X',
    ylabel='Y',
    zlabel='Z',
)
ax.view_init(40, -30, 0)
ax.set_box_aspect(None, zoom=0.9)

fig.colorbar(C, ax=ax, fraction=0.02, pad=0.1, label='Voltage')

plt.show()
