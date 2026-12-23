import numpy as np

from emsim.grid import Mesh2D

class Simulation:
    def __init__(self, components, n, xlim, ylim) -> None:
        self.components = components
        self.mesh = Mesh2D(n[0], n[1], xlim, ylim)

        mesh_shape = self.mesh.shape()

        self.E = [
                np.zeros(mesh_shape),
                np.zeros(mesh_shape)
                ]

        self.B = [
                np.zeros(mesh_shape),
                np.zeros(mesh_shape)
        ]

    def simulate(self):
        for comp in self.components:
            if comp.get_type() == "B":
                Bx, By = comp.simulate(self.mesh)
                self.B[0] += Bx
                self.B[1] += By
            elif comp.get_type() == "E":
                Ex, Ey = comp.simulate(self.mesh)
                self.E[0] += Ex
                self.E[1] += Ey
            else:
                print("Invalid component type.")

    def get_E(self):
        Ex = self.E[0]
        Ey = self.E[1]
        E_norm = np.sqrt(Ex ** 2 + Ey ** 2)
        return Ex / E_norm, Ey / E_norm, E_norm

    def get_B(self):
        Bx = self.B[0]
        By = self.B[1]
        B_norm = np.sqrt(Bx ** 2 + By ** 2)
        return Bx / B_norm, By / B_norm, B_norm
