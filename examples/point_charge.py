import plotly.graph_objects as go
import numpy as np

from emsim import Simulation
from emsim.statics import PointCharge
from emsim.util import extract_and_ravel

nx = 50
ny = nx
nz = nx
xlim = (-1e-9, 1e-9)
ylim = xlim
zlim = xlim

charge1 = PointCharge((0.0, 0.0, 0.0))
sim = Simulation([charge1], (nx, ny, nz), xlim, ylim, zlim)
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
fig.write_html("point_charge.html")
