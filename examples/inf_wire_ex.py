import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim.statics import InfiniteWire
from emsim.grid import Mesh2D

nx = 20
ny = nx
xlim = (-1, 1)
ylim = xlim

mesh = Mesh2D(nx, ny, xlim, ylim)

I = 3
wire_pos = (-0.5, 0.5)
wire = InfiniteWire(mesh, wire_pos)
B_x, B_y = wire.simulate(I)

B_norm = np.sqrt(B_x ** 2 + B_y ** 2)
Bx_norm = B_x / B_norm
By_norm = B_y / B_norm

fig, ax = plt.subplots()
ax.quiver(mesh.X, mesh.Y, Bx_norm, By_norm, B_norm, cmap="viridis")

plt.ioff()
plt.show()
