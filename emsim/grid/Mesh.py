import numpy as np

class Mesh:
    def __init__(self, nx, ny, nz, xlim, ylim, zlim):
        x = np.linspace(xlim[0], xlim[1], num=nx)
        y = np.linspace(ylim[0], ylim[1], num=ny)
        z = np.linspace(zlim[0], zlim[1], num=nz)
        self.X, self.Y, self.Z = np.meshgrid(x, y, z, indexing="ij")

    def cart_to_cyl(self):
        R = np.sqrt(self.X ** 2 + self.Y ** 2)
        PHI = np.atan2(self.Y, self.X)
        return R, PHI, self.Z
    
    def get_grid(self):
        return self.X, self.Y, self.Z

    def shape(self):
        return self.X.shape
