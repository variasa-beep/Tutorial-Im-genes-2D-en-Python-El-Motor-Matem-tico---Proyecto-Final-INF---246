import matplotlib.pyplot as plt
import numpy as np

puntos = np.array([
    [1, 1],
    [4, 1],
    [2.5, 4]
])

def rotar (puntos, angulo_grados):
    angulo = np.radians(angulo_grados)
    matriz_rotacion = np.array([
        [np.cos(angulo), -np.sin(angulo)],
        [np.sin(angulo), np.cos(angulo)]
    ])
    return puntos @ matriz_rotacion.T

plt.figure()
original = np.vstack((puntos, puntos[0]))
plt.plot(original[:, 0], original[:, 1], label='Original')

abajo = rotar(puntos, 180)
abajo = np.vstack((abajo, abajo[0]))
plt.plot(abajo[:, 0], abajo[:, 1], label='Rotado (180°)')

derecha = rotar(puntos, -90)
derecha = np.vstack((derecha, derecha[0]))
plt.plot(derecha[:, 0], derecha[:, 1], label='Rotado (-90°)')

izquierda = rotar(puntos, 90)
izquierda = np.vstack((izquierda, izquierda[0]))
plt.plot(izquierda[:, 0], izquierda[:, 1], label='Rotado (90°)')

plt.gca().set_aspect('equal', adjustable='box')
plt.legend()
plt.grid(True)
plt.title('Rotación de puntos')

plt.show()