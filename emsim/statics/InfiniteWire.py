import numpy as np

MU0 = 4 * np.pi * 10 ** -7

class InfiniteWire:
    def __init__(self, I, pos):
        self.I = I
        self.x0 = pos[0]
        self.y0 = pos[1]
        self.z0 = pos[2]
        self.type = "B"
    
    def simulate(self, grid):
            # Translate the grid.
            X, Y, Z= grid.get_grid()
            Xt = X - self.x0
            Yt = Y - self.y0
            Zt = Z - self.z0

            # Compute in polar form.
            R = np.sqrt(Xt ** 2 + Yt ** 2)
            PHI = np.atan2(Yt, Xt)
            Z = Zt
            B_phi = (MU0 * self.I) / (2 * np.pi * R + 1e-12)

            # Compute B in Cartesian form.
            Bx = -B_phi * np.sin(PHI)
            By = B_phi * np.cos(PHI)
            Bz = np.zeros_like(PHI)

            return np.stack([Bx, By, Bz])

    def get_type(self):
        return self.type
