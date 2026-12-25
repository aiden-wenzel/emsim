import numpy as np

Q = 1.602176634e-19 # C
ESP0 = 8.8541878188e-12 # F m^-1

class PointCharge:
    def __init__(self, pos, q=Q):
        self.pos = pos
        self.q = q
        self.type = "E"
        
    def simulate(self, grid):
        X, Y, Z = grid.get_grid()
        dispX = X - self.pos[0] + 1e-12
        dispY = Y - self.pos[1] + 1e-12
        dispZ = Z - self.pos[2] + 1e-12
        
        mags = np.sqrt(dispX**2 + dispY**2 + dispZ**2) ** 3
        a = self.q / (4 * np.pi * ESP0)
        
        Ex = a * dispX * (mags) ** -1
        Ey = a * dispY * (mags) ** -1
        Ez = a * dispZ * (mags) ** -1

        return np.stack([Ex, Ey, Ez])

    def get_type(self):
        return self.type
