from scipy.integrate import quad
import numpy as np

ESP0 = 8.8541878188e-12 # F m^-1

class RingCharge:
    def __init__(self, r, pl):
        self.r = r
        self.pl = pl
        self.type = "E"

    def simulate(self, grid):
        R, PHI, Z = grid.cart_to_cyl()

        Ex = np.zeros_like(R)
        Ey = np.zeros_like(R)
        Ez = np.zeros_like(R)

        R3_of_theta = lambda theta, r: (r[0]**2 + self.r ** 2 - 2*r[0]*self.r * np.cos(r[1] - theta) + r[2]**2) ** (-3/2)
        E_x_int = lambda theta, r: (r[0]*np.cos(r[1]) - self.r*np.cos(theta)) * R3_of_theta(theta, r)
        E_y_int = lambda theta, r: (r[0]*np.sin(r[1]) - self.r*np.sin(theta)) * R3_of_theta(theta, r)
        E_z_int = lambda theta, r: r[2] * R3_of_theta(theta, r)
        
        coef = self.pl * self.r / (4 * np.pi * ESP0)
        for i in range(Ex.shape[0]):
            for j in range(Ex.shape[1]):
                for k in range(Ex.shape[2]):
                    a = [R[i, j, k], PHI[i, j, k], Z[i, j, k]]
                    Ex[i, j, k] = coef * quad(E_x_int, 0, 2*np.pi, args=(a,))[0]
                    Ey[i, j, k] = coef * quad(E_y_int, 0, 2*np.pi, args=(a,))[0]
                    Ez[i, j, k] = coef * quad(E_z_int, 0, 2*np.pi, args=(a,))[0]

        return np.stack([Ex, Ey, Ez])
    
    def get_type(self):
        return self.type
