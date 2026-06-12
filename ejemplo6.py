import pygame
import sys

pygame.init()

ancho = 700
alto = 700
reloj = pygame.time.Clock()

pantalla = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption('Principio UNO')

# Cargar imagen (asegúrate que pelota.png esté en la misma carpeta)
try:
    sprite = pygame.image.load("pelota.jpeg").convert_alpha()
except:
    print("Error: No se encontró 'pelota.png'")
    pygame.quit()
    sys.exit()

run = True
bg = (50, 50, 50)
negro = (0, 0, 0)

def obtener_frame(panel, frame, ancho, alto, escala, color):
    img = pygame.Surface((ancho, alto)).convert_alpha()
    img.blit(panel, (0, 0), (frame * 74.5, 0, ancho, alto))
    img = pygame.transform.scale(img, (ancho * escala, alto * escala))
    img.set_colorkey(color)
    return img

frames = []
fps = 21

for i in range(fps):
    frames.append(obtener_frame(sprite, i, 76, 150, 4, negro))

f_idx = 0

while run:
    pantalla.fill(bg)

    pantalla.blit(frames[f_idx], (200, 200))
    f_idx = (f_idx + 1) % len(frames)

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            run = False

    pygame.display.update()
    reloj.tick(fps)

pygame.quit()