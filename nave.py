import pygame
from parametros import Parametros

class Nave:
    """ Clase para definir la nave principal del juego. """
    
    def __init__(self , Disparo_lateral):
        """ Definimos la imagen de la nave, y calculamos la posición de inicio."""
        self.parametros = Parametros()
        # Obtenemos los datos de la pantalla de la clase princial y guardamos su rectángulo
        self.pantalla = Disparo_lateral.pantalla
        self.rect_pantalla = Disparo_lateral.pantalla.get_rect()
        # Cargamos la imagen de la nave y obtenemos su rectángulo
        self.imagen_nave = pygame.image.load("imagenes\imagen_nave.bmp")
        self.rect = self.imagen_nave.get_rect()
        # Calculamos la mitad del lado izquierdo de la pantalla para incializar la nave:
        self.rect.midleft = self.rect_pantalla.midleft

        self.permitir_movimiento_arriba = False # Banderas para permitir el moviento de la nave
        self.permitir_movimiento_abajo = False


    def dibuja_nave(self):
        """ Método que dibuja la nave en pantalla. """

        if self.permitir_movimiento_arriba and self.rect.top >  self.rect_pantalla.top :
             self.rect.y -= self.parametros.vel_nave

        if self.permitir_movimiento_abajo and self.rect.bottom <  self.rect_pantalla.bottom :
             self.rect.y += self.parametros.vel_nave

        self.pantalla.blit(self.imagen_nave , self.rect) # El método blit recibe dos argumentos, la imagen a cargar y su posicion

    def center_nave(self):
        """ Centra la nave en la pantalla. """
        self.rect.midleft = self.rect_pantalla.midleft  # Reposiciona la nave al inicio