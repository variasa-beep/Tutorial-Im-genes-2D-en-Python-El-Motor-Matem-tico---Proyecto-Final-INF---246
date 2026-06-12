import numpy as np
import matplotlib.pyplot as plt

puntos = np.array([
    [2, 2],
    [8, 2],
    [5, 7]])

angulo = 90
rad = np.radians(angulo)

R = np.array([
    [np.cos(rad), -np.sin(rad)],
    [np.sin(rad), np.cos(rad)]
])

print("Matriz de rotación(45°):")
print(R)

print("\nPuntos originales:")
print(puntos)

puntos_rotados = puntos @ R.T
print("\nPuntos rotados:")
print(puntos_rotados)

plt.figure()
original = np.vstack((puntos, puntos[0]))
plt.plot(original[:, 0], original[:, 1], label='Original')

rotado = np.vstack((puntos_rotados, puntos_rotados[0]))
plt.plot(rotado[:, 0], rotado[:, 1], label='Rotado (45°)')

plt.gca().set_aspect('equal', adjustable='box')
plt.grid(True)
plt.title('Rotación de puntos')
plt.legend()
plt.show()