import numpy as np
import matplotlib.pyplot as plt
plt.ion()

from emsim import Simulation
from emsim.statics import InfiniteWire
from emsim.grid import Mesh2D

nx = 40
ny = nx
xlim = (-1, 1)
ylim = xlim

I = 3
wire_pos = (-0.5, 0.5)
wire = InfiniteWire(I, wire_pos)
wire2 = InfiniteWire(I, (0.5, 0.5))

sim = Simulation([wire, wire2], (nx, ny), xlim, ylim)
sim.simulate()
Bx_norm, By_norm, B_norm = sim.get_B()

fig, ax = plt.subplots()
ax.quiver(sim.mesh.X, sim.mesh.Y, Bx_norm, By_norm, B_norm, cmap="viridis")

plt.ioff()
plt.show()
