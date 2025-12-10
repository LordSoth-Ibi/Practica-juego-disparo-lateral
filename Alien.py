import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """ Clase para generar un alienígena. """
    
    def __init__(self, run_game):
        super().__init__()
        self.parametros = run_game.parametros
        self.image = pygame.image.load('imagenes/izquierda.bmp')
        self.rect = self.image.get_rect()
        self.parametros.velocidad_alien
        self.pantalla = run_game.pantalla
        self.rect.x = run_game.parametros.ancho_pantalla - (10 + self.rect.width)
        self.rect.y = 10    

    def update(self):
        """ Mueve el alien a la izquierda. """
        self.rect.y += self.parametros.velocidad_alien
        
    
    def comprueba_limites_pantalla(self):
        """ Comprueba si el alien ha llegado al borde de la pantalla. """
        pantalla_rect = self.pantalla.get_rect()
        if (self.rect.bottom >= pantalla_rect.bottom) or (self.rect.top <= 0 ):
            return True
            print("llega al borde")
