import pygame
import random
import os

carpeta_script = os.path.dirname(os.path.abspath(__file__))


os.chdir(carpeta_script)

pygame.init()

#dimensiones de la pantalla de juego

ANCHO = 800
ALTO = 600
VENTANA = pygame.display.set_mode((ANCHO, ALTO))

#Título del juego que se verá en pantalla

pygame.display.set_caption("Space invaders Ucademy 👽👾")

BLANCO = (255, 255, 255)
VERDE = (0, 255, 0)
NEGRO = (0, 0, 0)

clock = pygame.time.Clock()

#cargar imagenes

fondo = pygame.image.load("fondo.png")
nave_img = pygame.image.load("nave.png")
alien_img = pygame.image.load("alien.png")

#reescalar las img

fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))
nave_img = pygame.transform.scale(nave_img, (64,64))
alien_img = pygame.transform.scale(alien_img, (40, 40))


#obtener la posición de la nave y del alien

jugador_ancho, jugador_alto = nave_img.get_rect().size

enemigo_ancho, enemigo_alto = alien_img.get_rect().size

#configurar al jugador

jugador_x = ANCHO // 2 - jugador_ancho // 2

jugador_y = ALTO - jugador_alto - 20

#velocidad del movimiento

jugador_velocidad = 5

#edición de las balas

bala_ancho = 5
bala_alto = 15
bala_velocidad = 10
bala_activa = False

bala_x = 0
bala_y = 0

#editar al enemigo

num_enemigos = 100
enemigos = []

for i in range (num_enemigos):
    enemigo_x = random.randint(0, ANCHO - enemigo_ancho)
    #genera un número aleatorio entre esos valores
    enemigo_y = random.randint(50, 200)
    enemigo_velocidad = 2
    enemigos.append([enemigo_x, enemigo_y, enemigo_velocidad])
    
#crear funciones auxiliares .blit te permite poner img encima de img

def dibujar_jugador(x, y):
    VENTANA.blit(nave_img, (x, y))
    
def dibujar_bala(x, y):
    pygame.draw.rect(VENTANA, VERDE, (x, y, bala_ancho, bala_alto))

def dibujar_enemigo(enemigo):
    x, y, vel_x = enemigo
    VENTANA.blit(alien_img, (x, y))
    
def hay_colision(rect1, rect2):
    return rect1.colliderect(rect2)

#bucle principal del videojuego

ejecutando = True
puntaje = 0
fuente = pygame.font.SysFont(None, 30)


#bucle que limitamos a 60 fps

while ejecutando:
    clock.tick(60)
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
            
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        jugador_x -= jugador_velocidad #restar velocidd para llevarlo a la izquierda
        
    if teclas[pygame.K_RIGHT]:
        jugador_x += jugador_velocidad
        
    if teclas[pygame.K_SPACE]:
        if not bala_activa:
            bala_x = jugador_x + jugador_ancho // 2 - bala_ancho // 2
            bala_y = jugador_y
            bala_activa = True
#limitar el movimiento del jugador para que no se salga de la pantalla       
    if jugador_x < 0:
        jugador_x = 0
    if jugador_x + jugador_ancho > ANCHO:
        jugador_x = ANCHO - jugador_ancho            

#movimiento de la bala
    if bala_activa:
        bala_y -= bala_velocidad
        if bala_y + bala_alto < 0:
            bala_activa = False
            
#movimiento de los enemigos y colisiones

    for enemigo in enemigos:
        enemigo[0] += enemigo[2] #mover el enemigo en x según su velocidad
        if enemigo[0] <= 0 or enemigo[0] + enemigo_ancho >= ANCHO:
            enemigo[2] =- enemigo[2] #cambiar dirección del enemigo
            enemigo[1] += 20 #bajar al enemigo
            
        #verificar colisión con la bala
        if bala_activa:
            rect_bala = pygame.Rect(bala_x, bala_y, bala_ancho, bala_alto)
            rect_enemigo = pygame.Rect(enemigo[0], enemigo[1], enemigo_ancho, enemigo_alto)
                
            jugador_rect = pygame.Rect(jugador_x, jugador_y, jugador_ancho, jugador_alto)
            enemigo_rect = pygame.Rect(enemigo[0], enemigo[1], enemigo_ancho, enemigo_alto)
            
            if bala_activa:
                bala_rect = pygame.Rect(bala_x, bala_y, bala_ancho, bala_alto)
                if hay_colision(bala_rect, enemigo_rect):
                    bala_activa = False
                    enemigos.remove(enemigo)
                    puntaje += 1
                    enemigo[0] = random.randint(0, ANCHO - enemigo_ancho)
                    enemigo[1] = random.randint(50, 200)

#dibujado de los elementos en pantalla
    VENTANA.blit(fondo, (0, 0))
    dibujar_jugador(jugador_x, jugador_y)
    
    if bala_activa:
        dibujar_bala(bala_x, bala_y)
        
    for enemigo in enemigos:
        dibujar_enemigo(enemigo)
        
    texto_puntaje = fuente.render(f"Puntuación: {puntaje}", True, BLANCO)
    VENTANA.blit(texto_puntaje, (10, 10))
    
    #actualizar la pantalla con lo que hemos dibujado
    pygame.display.flip()
pygame.quit()
    