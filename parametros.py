class Parametros:
    """ Clase para definir los parametros generales del juego."""
    def __init__(self):
        # Parámetros de la pantalla:
        self.alto_pantalla = 800
        self.ancho_pantalla = 1200
        self.color_fondo = (45,67,88)
        # Parámetros de la nave:
        self.vel_nave = 5
        self.vidas_nave = 3
        # Parámetros de las balas:
        self.velocidad_bala = 6.0
        self.largo_bala = 10
        self.ancho_bala = 3
        self.color_bala = (255,255,255)
        self.max_balas_disparadas = 20
        # Parámetros de los aliens:
        self.velocidad_alien = 1
        self.velocidad_descenso_alien = 10
        self.maximo_alien_llega_fondo = 3
        self.victoria_aliens_destruidos = 100
        