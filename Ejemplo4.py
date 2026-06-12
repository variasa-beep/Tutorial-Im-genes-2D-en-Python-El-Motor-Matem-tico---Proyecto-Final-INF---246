import matplotlib.pyplot as plt
import numpy as np

casa = np.array([
    [1, 1],
    [4, 1],
    [4, 3],
    [2.5, 4],
    [1, 3],
    [1, 1]
])

puerta = np.array([
    [2, 1],
    [2, 2],
    [3, 2],
    [3, 1],
    [2, 1]
])

R = np.array([
    [0, -1],
    [1, 0]
])

casa_rot = casa @ R.T
puerta_rot = puerta @ R.T

plt.figure()
plt.plot(casa_rot[:, 0], casa_rot[:, 1], label='Casa Rotada')
plt.plot(puerta_rot[:, 0], puerta_rot[:, 1], label='Puerta Rotada')
plt.scatter(casa_rot[:-1, 0], casa_rot[:-1, 1], label='Puntos de la Casa')
plt.gca().set_aspect('equal', adjustable='box')
plt.grid(True)
plt.title('Casa y Puerta Rotadas 90°')
plt.show()