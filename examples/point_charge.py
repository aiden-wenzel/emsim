import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim.statics import PointCharge
from emsim.grid import Mesh2D

nx = 10
ny = nx
xlim = (-1e-12, 1e-12)
ylim = xlim

mesh = Mesh2D(nx, ny, xlim, ylim)
charge1 = PointCharge((0.0, 0.0), mesh)
Ex, Ey = charge1.simulate()

E_norm = np.sqrt(Ex ** 2 + Ey ** 2)
Ex_norm = Ex / E_norm
Ey_norm = Ey / E_norm

fig, ax, = plt.subplots()
# ax.quiver(mesh.X, mesh.Y, Ex_norm, Ey_norm, E_norm, cmap="viridis")
ax.contourf(mesh.X, mesh.Y, Ex_norm)

plt.ioff()
plt.show()
