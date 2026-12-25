import plotly.graph_objects as go
import numpy as np

from emsim import Simulation
from emsim.statics import PointCharge

Q = 1.602176634e-19 # C
ESP0 = 8.8541878188e-12 # F m^-1

nx = 10
ny = nx
nz = nx
xlim = (-1e-9, 1e-9)
ylim = xlim
zlim = xlim

charge1 = PointCharge((-0.5e-9, 0.0, 0.0), q=-Q)
charge2 = PointCharge((0.5e-9, 0.0, 0.0), q=Q)

sim = Simulation([charge1, charge2], (nx, ny, nz), xlim, ylim, zlim)
sim.simulate()

Ex, Ey, Ez = sim.get_E()

fig = go.Figure(data=go.Cone(
    x=sim.mesh.X.ravel(),
    y=sim.mesh.Y.ravel(),
    z=sim.mesh.Z.ravel(),
    u=Ex.ravel(),
    v=Ey.ravel(),
    w=Ez.ravel(),
    colorscale="Plasma",
    sizemode="scaled",
))

fig.update_layout(scene=dict(aspectmode="data"))
fig.write_html("dipole.html")
