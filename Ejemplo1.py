import matplotlib.pyplot as plt
import numpy as np

puntos = np.array([
    [1, 1],
    [4, 1],
    [4, 3],
    [2.5, 4],
    [1, 3],
    [1, 1]])

puerta = np.array([
    [2, 1],
    [2, 2],
    [3, 2],
    [3, 1],
    [2, 1]])

plt.figure()

plt.plot(puntos[:, 0], puntos[:, 1])
plt.plot(puerta[:, 0], puerta[:, 1])

plt.scatter(puntos[:-1, 0], puntos[:-1, 1])
plt.gca().set_aspect('equal', adjustable='box')
plt.grid(True)
plt.title('Plano de la casa')

plt.show()