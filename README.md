# Snake con Enemigos

Juego simple hecho con Pygame donde controlas una serpiente que come comida y evita enemigos.

## Funcionalidad
- Control de la serpiente (movimiento por cuadricula).
- Generación de comida (aumenta la puntuación y el tamaño de la serpiente).
- Enemigos móviles: colisión con ellos provoca Game Over.
- Menú de inicio y pantalla de Game Over con opción de reintentar.
- Puntuación mostrada en pantalla.

## Archivos importantes
- `proyect_pygame.py` — juego principal, loop y lógica.
  - Clases: `Serpiente`, `Enemigo`
  - Funciones: `juego_principal`, `mostrar_menu`, `mostrar_game_over`

## Requisitos
- Python 3.8+
- Pygame

Instalación:
```sh
pip install pygame
```

## Ejecutar
```sh
python proyect_pygame.py
```

## Controles
- Flechas: mover la serpiente
- ENTER: iniciar / reintentar
- Q: salir del menú

## Configuración rápida
- Ajusta `TAMAÑO_BLOQUE` y `VELOCIDAD` en `proyect_pygame.py` para cambiar jugabilidad.