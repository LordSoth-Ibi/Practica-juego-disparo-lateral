import pygame
from pygame.sprite import Sprite
from nave import Nave

class Bala(Sprite):
    """ Clase para gestionar las balas disparadas que hereda de la clase Sprite """
    def __init__(self,run_game):
        super().__init__() # método super() para heredar bien de Sprinte
        self.pantalla = run_game.pantalla
        self.parametros = run_game.parametros
        self.color_bala = self.parametros.color_bala
        # crea un rectángulo para la bala en la posición 0,0:
        self.rect = pygame.Rect(0,0, self.parametros.largo_bala , self.parametros.ancho_bala)
        # establece la posición inicial de la bala:
        self.rect.midleft = run_game.nave.rect.midright
        # guarda la posicion de la bala como flotante
        self.x = float(self.rect.x)

    def update(self):
        """ Método mover la bala."""
        # Actualiza la posición de la bala.
        self.x += self.parametros.velocidad_bala
        # Actualiza la posición del rectángulo:
        self.rect.x = self.x

    def dibuja_bala(self):
        """  Método para dibujar la bala en pantalla."""
        pygame.draw.rect(self.pantalla , self.color_bala , self.rect) #dibuja la bala en pantalla con los argumentos necesarios
        
