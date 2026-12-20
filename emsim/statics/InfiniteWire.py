import numpy as np

MU0 = 4 * np.pi * 10 ** -7

class InfiniteWire:
    def __init__(self, grid, pos):
        self.grid = grid
        self.x0 = pos[0]
        self.y0 = pos[1]
    
    def simulate(self, I):
            # Translate the grid.
            X, Y = self.grid.get_grid()
            Xt = X - self.x0
            Yt = Y - self.y0

            # Compute in polar form.
            R = np.sqrt(Xt ** 2 + Yt ** 2)
            PHI = np.atan2(Yt, Xt)
            B_phi = (MU0 * I) / (2 * np.pi * R + 1e-12)

            # Compute B in Cartesian form.
            B_x = -B_phi * np.sin(PHI)
            B_y = B_phi * np.cos(PHI)
            return (B_x, B_y)
