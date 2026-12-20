import matplotlib
matplotlib.use("QtAgg")
import numpy as np
import matplotlib.pyplot as plt

SIZE = 200
MAX_TIME = 250
imp0 = 377.0

space = np.arange(0, SIZE)
ez = np.zeros(SIZE)
hy = np.zeros(SIZE)

plt.ion()
fig, ax, = plt.subplots()
line, = ax.plot(space, ez)
ax.set_ylim(-1.2, 1.2)
ax.set_xlabel("Space (mm)")
ax.set_ylabel("Ez")

for t in range(MAX_TIME):
    
    # Update magnetic field.
    for n in range(SIZE-1):
        hy[n] = hy[n] + (ez[n + 1] - ez[n]) / imp0

    # Update electric field.k
    for n in range(SIZE):
        ez[n] = ez[n] + (hy[n] - hy[n - 1]) * imp0
    
    ez[0] = np.exp(-(t - 30.0) * (t - 30.0) / 100.0)

    line.set_ydata(ez)
    fig.canvas.draw_idle()
    plt.pause(0.01)

plt.ioff()
plt.show()
