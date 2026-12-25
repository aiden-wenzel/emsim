import plotly.graph_objects as go
import numpy as np

from emsim import Simulation
from emsim.statics import InfiniteWire
from emsim.util import extract_and_ravel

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
B = sim.get_B()
Bx, By, Bz = extract_and_ravel(B)

fig = go.Figure(data=go.Cone(
    x=sim.mesh.X.ravel(),
    y=sim.mesh.Y.ravel(),
    z=sim.mesh.Z.ravel(),
    u=Bx,
    v=By,
    w=Bz,
    colorscale="Plasma",
    sizemode="scaled",
))

fig.update_layout(scene=dict(aspectmode="data"))
fig.write_html("inf_wire_ex.html")
