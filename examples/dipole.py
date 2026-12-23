import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim import Simulation
from emsim.statics import PointCharge
from emsim.grid import Mesh2D

Q = 1.602176634e-19 # C
ESP0 = 8.8541878188e-12 # F m^-1

nx = 40
ny = nx
xlim = (-1e-9, 1e-9)
ylim = xlim

charge1 = PointCharge((-0.5e-9, 0.0), q=-Q)
charge2 = PointCharge((0.5e-9, 0.0), q=Q)

sim = Simulation([charge1, charge2], (40, 40), xlim, ylim)
sim.simulate()

Ex_norm, Ey_norm, E_norm = sim.get_E()

fig, ax, = plt.subplots()
ax.quiver(sim.mesh.X, sim.mesh.Y, Ex_norm, Ey_norm, E_norm, cmap="viridis")
plt.ioff()
plt.show()
