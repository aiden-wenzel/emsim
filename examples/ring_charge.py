import plotly.graph_objects as go

from emsim import Simulation
from emsim.statics import RingCharge

Q = 1.602176634e-19 # C
ESP0 = 8.8541878188e-12 # F m^-1

nx = 40
ny = nx
nz = nx
xlim = (-1e-6, 1e-6)
ylim = xlim
zlim = xlim

ring = RingCharge(0.25e-6, 1e-12)
sim = Simulation([ring], (nx, ny, nz), xlim, ylim, zlim)
sim.simulate()
# Exn, Eyn, Ezn, En = sim.get_E()
Exn, Eyn, Ezn = sim.get_E()

fig = go.Figure(data=go.Cone(
    x=sim.mesh.X.ravel(),
    y=sim.mesh.Y.ravel(),
    z=sim.mesh.Z.ravel(),
    u=Exn.ravel(),
    v=Eyn.ravel(),
    w=Ezn.ravel(),
    colorscale="Plasma",
    sizemode="scaled",
))

fig.update_layout(scene=dict(aspectmode="data"))
fig.write_html("ring_charge.html")
