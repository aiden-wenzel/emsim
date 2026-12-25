import plotly.graph_objects as go

from emsim import Simulation
from emsim.statics import RingCharge
from emsim.util import extract_and_ravel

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
fig.write_html("ring_charge.html")
