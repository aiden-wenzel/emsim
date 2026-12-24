import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim import Simulation
from emsim.statics import InfiniteWire
from emsim.grid import Mesh

nx = 40
ny = nx
nz = nx
xlim = (-1, 1)
ylim = xlim
zlim = (0, 1)

I = 3
wire_pos = (-0.5, 0.5, 0.0)
wire = InfiniteWire(I, wire_pos)
wire2 = InfiniteWire(I, (0.5, 0.5, 0.0))

sim = Simulation([wire, wire2], (nx, ny, nz), xlim, ylim, zlim)
sim.simulate()
Bx_norm, By_norm, Bz_norm, B_norm = sim.get_B()

fig, ax = plt.subplots()
ax.quiver(
    sim.mesh.X[:, :, 0],
    sim.mesh.Y[:, :, 0],
    Bx_norm[:, :, 0],
    By_norm[:, :, 0],
    B_norm[:, :, 0],
    cmap="viridis"
)
plt.ioff()
plt.show()
