import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim import Simulation
from emsim.statics import PointCharge
from emsim.grid import Mesh

Q = 1.602176634e-19 # C
ESP0 = 8.8541878188e-12 # F m^-1

nx = 40
ny = nx
nz = nx
xlim = (-1e-9, 1e-9)
ylim = xlim
zlim = (0, 1)

charge1 = PointCharge((-0.5e-9, 0.0, 0.0), q=-Q)
charge2 = PointCharge((0.5e-9, 0.0, 0.0), q=Q)

sim = Simulation([charge1, charge2], (nx, ny, nz), xlim, ylim, zlim)
sim.simulate()

Ex_norm, Ey_norm, Ez_norm, E_norm = sim.get_E()

fig, ax, = plt.subplots()
ax.quiver(
    sim.mesh.X[:, :, 0],
    sim.mesh.Y[:, :, 0],
    Ex_norm[:, :, 0],
    Ey_norm[:, :, 0],
    E_norm[:, :, 0],
    cmap="viridis"
)
plt.ioff()
plt.show()
