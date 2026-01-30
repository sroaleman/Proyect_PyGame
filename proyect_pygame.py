import pygame
import random
import sys

# Inicializar Pygame
pygame.init()

# Constantes
ANCHO, ALTO = 600, 600
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
BLANCO = (255, 255, 255)
AMARILLO = (255, 255, 0)
TAMAÑO_BLOQUE = 20
VELOCIDAD = 10

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption('Snake con Enemigos - Proyecto Pygame')
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 36)

# Función para generar comida
def generar_comida():
    return (random.randint(0, (ANCHO - TAMAÑO_BLOQUE)//TAMAÑO_BLOQUE) * TAMAÑO_BLOQUE,
            random.randint(0, (ALTO - TAMAÑO_BLOQUE)//TAMAÑO_BLOQUE) * TAMAÑO_BLOQUE)

# Función para generar enemigo
def generar_enemigo():
    return (random.randint(0, (ANCHO - TAMAÑO_BLOQUE)//TAMAÑO_BLOQUE) * TAMAÑO_BLOQUE,
            random.randint(0, (ALTO - TAMAÑO_BLOQUE)//TAMAÑO_BLOQUE) * TAMAÑO_BLOQUE)

# Función para dibujar texto
def dibujar_texto(texto, tamaño, color, x, y):
    fuente_temp = pygame.font.Font(None, tamaño)
    superficie = fuente_temp.render(texto, True, color)
    pantalla.blit(superficie, (x, y))

# Función menú principal
def mostrar_menu():
    seleccionar = True
    while seleccionar:
        pantalla.fill(NEGRO)
        dibujar_texto("SNAKE CON ENEMIGOS", 60, VERDE, 80, 100)
        dibujar_texto("Presiona ENTER para jugar", 30, BLANCO, 120, 300)
        dibujar_texto("Presiona Q para salir", 30, BLANCO, 150, 350)
        dibujar_texto("Controles: Flechas del teclado", 25, AMARILLO, 100, 420)
        dibujar_texto("Come amarillo, evita rojo", 25, AMARILLO, 120, 460)
        pygame.display.flip()
        reloj.tick(10)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    seleccionar = False
                if evento.key == pygame.K_q:
                    return False
    return True

# Función pantalla de Game Over
def mostrar_game_over(puntuacion):
    game_over = True
    while game_over:
        pantalla.fill(NEGRO)
        dibujar_texto("GAME OVER", 80, ROJO, 150, 100)
        dibujar_texto(f"Puntuación Final: {puntuacion}", 40, BLANCO, 120, 250)
        dibujar_texto("¡Fuiste atacado por un enemigo!", 30, AMARILLO, 80, 350)
        dibujar_texto("Presiona ENTER para volver al menú", 25, VERDE, 80, 450)
        pygame.display.flip()
        reloj.tick(10)
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    game_over = False
    return True


# Clase Serpiente
class Serpiente:
    def __init__(self):
        self.cuerpo = [(ANCHO // 2, ALTO // 2)]
        self.direccion = (TAMAÑO_BLOQUE, 0)
        self.siguiente_direccion = self.direccion

    def mover(self):
        self.direccion = self.siguiente_direccion
        nueva_cabeza = (self.cuerpo[0][0] + self.direccion[0], 
                       self.cuerpo[0][1] + self.direccion[1])
        self.cuerpo.insert(0, nueva_cabeza)

    def crecer(self):
        pass

    def dibujar(self):
        for segmento in self.cuerpo:
            pygame.draw.rect(pantalla, VERDE, (*segmento, TAMAÑO_BLOQUE, TAMAÑO_BLOQUE))

    def colision_cuerpo(self):
        return self.cuerpo[0] in self.cuerpo[1:]

    def colision_enemigos(self, enemigos):
        return self.cuerpo[0] in [(e.pos[0], e.pos[1]) for e in enemigos]

# Clase Enemigo
class Enemigo:
    def __init__(self):
        self.pos = generar_enemigo()
        self.dx = random.choice([-1, 1]) * TAMAÑO_BLOQUE
        self.dy = random.choice([-1, 1]) * TAMAÑO_BLOQUE

    def mover(self):
        self.pos = (self.pos[0] + self.dx, self.pos[1] + self.dy)
        if self.pos[0] <= 0 or self.pos[0] >= ANCHO - TAMAÑO_BLOQUE:
            self.dx *= -1
            self.pos = (max(0, min(self.pos[0], ANCHO - TAMAÑO_BLOQUE)), self.pos[1])
        if self.pos[1] <= 0 or self.pos[1] >= ALTO - TAMAÑO_BLOQUE:
            self.dy *= -1
            self.pos = (self.pos[0], max(0, min(self.pos[1], ALTO - TAMAÑO_BLOQUE)))

    def dibujar(self):
        pygame.draw.rect(pantalla, ROJO, (*self.pos, TAMAÑO_BLOQUE, TAMAÑO_BLOQUE))

# Función principal del juego
def juego_principal():
    serpiente = Serpiente()
    comida = generar_comida()
    enemigos = [Enemigo() for _ in range(3)]
    puntuacion = 0
    corriendo = True

    while corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return None, 0
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP and serpiente.direccion[1] == 0:
                    serpiente.siguiente_direccion = (0, -TAMAÑO_BLOQUE)
                if evento.key == pygame.K_DOWN and serpiente.direccion[1] == 0:
                    serpiente.siguiente_direccion = (0, TAMAÑO_BLOQUE)
                if evento.key == pygame.K_LEFT and serpiente.direccion[0] == 0:
                    serpiente.siguiente_direccion = (-TAMAÑO_BLOQUE, 0)
                if evento.key == pygame.K_RIGHT and serpiente.direccion[0] == 0:
                    serpiente.siguiente_direccion = (TAMAÑO_BLOQUE, 0)

        serpiente.mover()
        
        # Comprobar colisión con comida
        if serpiente.cuerpo[0] == comida:
            puntuacion += 10
            comida = generar_comida()
            if random.randint(1, 10) <= 3:
                enemigos.append(Enemigo())
        else:
            serpiente.cuerpo.pop()

        # Mover enemigos
        for enemigo in enemigos[:]:
            enemigo.mover()

        # Colisiones
        if (serpiente.cuerpo[0][0] < 0 or serpiente.cuerpo[0][0] >= ANCHO or
            serpiente.cuerpo[0][1] < 0 or serpiente.cuerpo[0][1] >= ALTO or
            serpiente.colision_cuerpo() or serpiente.colision_enemigos(enemigos)):
            return "game_over", puntuacion  # Devuelve la puntuación también

        # Dibujar
        pantalla.fill(NEGRO)
        serpiente.dibujar()
        pygame.draw.rect(pantalla, AMARILLO, (*comida, TAMAÑO_BLOQUE, TAMAÑO_BLOQUE))
        for enemigo in enemigos:
            enemigo.dibujar()
        dibujar_texto(f'Puntuación: {puntuacion}', 25, BLANCO, 10, 10)
        pygame.display.flip()
        reloj.tick(VELOCIDAD)

    return "game_over", puntuacion

# Bucle principal
if __name__ == "__main__":
    continuar = True
    while continuar:
        if mostrar_menu():
            resultado, puntuacion = juego_principal()
            if resultado == "game_over":
                continuar = mostrar_game_over(puntuacion)
            else:
                continuar = False
        else:
            continuar = False
    
    pygame.quit()
    sys.exit()
