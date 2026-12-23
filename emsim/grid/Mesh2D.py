import numpy as np

class Mesh2D:
    def __init__(self, nx, ny, xlim, ylim):
        x = np.linspace(xlim[0], xlim[1], num=nx)
        y = np.linspace(ylim[0], ylim[1], num=ny)
        self.X, self.Y = np.meshgrid(x, y)

    def cart_to_cyl(self):
        R = np.sqrt(self.X ** 2 + self.Y ** 2)
        PHI = np.atan2(self.Y, self.X)
        return R, PHI
    
    def get_grid(self):
        return self.X, self.Y

    def shape(self):
        return self.X.shape
