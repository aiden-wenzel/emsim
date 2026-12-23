import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim import Simulation
from emsim.statics import PointCharge
from emsim.grid import Mesh2D

nx = 20
ny = nx
xlim = (-1e-9, 1e-9)
ylim = xlim

charge1 = PointCharge((0.0, 0.0))
sim = Simulation([charge1], (nx, ny), xlim, ylim)
sim.simulate()
Ex_norm, Ey_norm, E_norm = sim.get_E()

fig, ax, = plt.subplots()
ax.quiver(sim.mesh.X, sim.mesh.Y, Ex_norm, Ey_norm, E_norm, cmap="viridis")
plt.ioff()
plt.show()
