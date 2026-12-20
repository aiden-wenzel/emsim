import numpy as np

Q = 1.602176634e-19 # C
ESP0 = 8.8541878188e-12 # F m^-1

class PointCharge:
    def __init__(self, pos, grid, q=Q):
        self.pos = pos
        self.grid = grid
        self.q = q
        
    def simulate(self):
        X, Y = self.grid.get_grid()
        dispX = X - self.pos[0] + 1e-12
        dispY = Y - self.pos[1] + 1e-12
        
        mags = np.sqrt(dispX**2 + dispY**2) ** 3
        a = self.q / (4 * np.pi * ESP0)
        
        Ex = a * dispX * (mags) ** -1
        Ey = a * dispY * (mags) ** -1

        return (Ex, Ey)
