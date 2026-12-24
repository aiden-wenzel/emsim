import numpy as np

from emsim.grid import Mesh

class Simulation:
    def __init__(self, components, n, xlim, ylim, zlim) -> None:
        self.components = components
        self.mesh = Mesh(n[0], n[1], n[2], xlim, ylim, zlim)

        mesh_shape = self.mesh.shape()

        self.E = [
                np.zeros(mesh_shape),
                np.zeros(mesh_shape),
                np.zeros(mesh_shape)
                ]

        self.B = [
                np.zeros(mesh_shape),
                np.zeros(mesh_shape),
                np.zeros(mesh_shape)
        ]

    def simulate(self):
        for comp in self.components:
            if comp.get_type() == "B":
                Bx, By, Bz = comp.simulate(self.mesh)
                self.B[0] += Bx
                self.B[1] += By
                self.B[2] += Bz
            elif comp.get_type() == "E":
                Ex, Ey, Ez = comp.simulate(self.mesh)
                self.E[0] += Ex
                self.E[1] += Ey
                self.E[2] += Ez
            else:
                print("Invalid component type.")

    def get_E(self):
        Ex = self.E[0]
        Ey = self.E[1]
        Ez = self.E[2]
        E_norm = np.sqrt(Ex ** 2 + Ey ** 2 + Ez ** 2)
        return Ex / E_norm, Ey / E_norm, Ez / E_norm, E_norm

    def get_B(self):
        Bx = self.B[0]
        By = self.B[1]
        Bz = self.B[2]
        B_norm = np.sqrt(Bx ** 2 + By ** 2 + Bz ** 2)
        return Bx / B_norm, By / B_norm, Bz / B_norm, B_norm
