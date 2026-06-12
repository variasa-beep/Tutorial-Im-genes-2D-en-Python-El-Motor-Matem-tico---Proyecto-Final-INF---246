import matplotlib.pyplot as plt
from matplotlib.widgets import Button
import numpy as np

# Configuración inicial de los puntos (P1 a P5, cerrando la figura)
# Usamos un rombo centrado en el origen
puntos_originales = np.array([
    [0, 1],   # P1
    [1, 0],   # P2
    [0, -1],  # P3
    [-1, 0],  # P4
    [0, 1]    # P5 (vuelve al inicio para cerrar)
])

factor_escala = 1.0
grados_rotacion = 0

def aplicar_transformaciones(puntos, escala, grados):
    # 1. Aplicar Escala
    puntos_transformados = puntos * escala
    
    # 2. Aplicar Rotación (Matriz de rotación)
    theta = np.radians(grados)
    c, s = np.cos(theta), np.sin(theta)
    matriz_R = np.array(((c, -s), (s, c)))
    
    return puntos_transformados @ matriz_R.T

def actualizar(event=None):
    global factor_escala, grados_rotacion
    puntos = aplicar_transformaciones(puntos_originales, factor_escala, grados_rotacion)
    linea.set_data(puntos[:, 0], puntos[:, 1])
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    plt.draw()

# --- Funciones del Menú ---
def ampliar(event):
    global factor_escala
    factor_escala *= 3
    actualizar()

def reducir(event):
    global factor_escala
    factor_escala /= 1.2
    actualizar()

def rotar(event):
    global grados_rotacion
    grados_rotacion += 15
    actualizar()

fig, ax = plt.subplots(figsize=(7, 7))
plt.subplots_adjust(bottom=0.2) 
ax.set_aspect('equal')
ax.grid(True, linestyle='--', alpha=0.6)

linea, = ax.plot([], [], 'r-o', linewidth=2)
actualizar()

ax_amp = plt.axes([0.1, 0.05, 0.2, 0.075])
ax_red = plt.axes([0.4, 0.05, 0.2, 0.075])
ax_rot = plt.axes([0.7, 0.05, 0.2, 0.075])

btn_amp = Button(ax_amp, '1. Ampliar')
btn_red = Button(ax_red, '2. Reducir')
btn_rot = Button(ax_rot, '3. Rotar')

btn_amp.on_clicked(ampliar)
btn_red.on_clicked(reducir)
btn_rot.on_clicked(rotar)

plt.title("Transformaciones Geométricas (P1...P5)")
plt.show()