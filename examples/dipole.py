import plotly.graph_objects as go
import numpy as np

from emsim import Simulation
from emsim.statics import PointCharge
from emsim.util import extract_and_ravel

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

E = sim.get_E()
Ex, Ey, Ez = extract_and_ravel(E)

fig = go.Figure(data=go.Cone(
    x=sim.mesh.X.ravel(),
    y=sim.mesh.Y.ravel(),
    z=sim.mesh.Z.ravel(),
    u=Ex,
    v=Ey,
    w=Ez,
    colorscale="Plasma",
    sizemode="scaled",
))

fig.update_layout(scene=dict(aspectmode="data"))
fig.write_html("dipole.html")
