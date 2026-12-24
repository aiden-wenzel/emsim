import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim import Simulation
from emsim.statics import PointCharge

nx = 20
ny = nx
nz = nx
xlim = (-1e-9, 1e-9)
ylim = xlim
zlim = (0, 1)

charge1 = PointCharge((0.0, 0.0, 0.0))
sim = Simulation([charge1], (nx, ny, nz), xlim, ylim, zlim)
sim.simulate()
Ex_norm, Ey_norm, Ez_norm, E_norm = sim.get_E()

fig, ax, = plt.subplots()
ax.quiver(
    sim.mesh.X[:, :, 0].squeeze(),
    sim.mesh.Y[:, :, 0].squeeze(),
    Ex_norm[:, :, 0].squeeze(),
    Ey_norm[:, :, 0].squeeze(),
    E_norm[:, :, 0].squeeze(),
    cmap="viridis"
)
plt.ioff()
plt.show()
