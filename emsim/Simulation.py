import numpy as np

from emsim.grid import Mesh

class Simulation:
    def __init__(self, components, n, xlim, ylim, zlim) -> None:
        self.components = components
        self.mesh = Mesh(n[0], n[1], n[2], xlim, ylim, zlim)

        nx, ny, nz = self.mesh.shape()
        stacked = (3, nx, ny, nz)

        self.E = np.zeros(stacked)
        self.B = np.zeros(stacked)

    def simulate(self):
        for comp in self.components:
            if comp.get_type() == "B":
                B = comp.simulate(self.mesh)
                self.B += B
            elif comp.get_type() == "E":
                E = comp.simulate(self.mesh)
                self.E += E
            else:
                print("Invalid component type.")

    def get_E(self):
        return self.E

    def get_B(self):
        return self.B
