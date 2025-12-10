import pygame
import sys
from parametros import Parametros
from nave import Nave
from bala import Bala
from Alien import Alien
from estadisticas import Estadisiticas_juego
from time import sleep

class Disparo_lateral:
    """ Clase principal del juego. """
    def __init__(self):
        """ Inicializamos los parámetros básicos del juego. """
        pygame.init() # Inicializa pygame.
        self.parametros = Parametros() #Instancia de la clase Parametros
        self.reloj_FPS = pygame.time.Clock() # Instanacia de la clase pygame.clock

        # Inicializamos la pantalla de juego
        self.pantalla = pygame.display.set_mode((self.parametros.ancho_pantalla,  self.parametros.alto_pantalla))
        pygame.display.set_caption("Disparo lateral by Rafiki")
        self.estadisticas = Estadisiticas_juego(self) # Instancia de la clase Estadísticas del juego
        self.nave = Nave(self) #creamos una instancia de la clase nave
        self.grupo_balas = pygame.sprite.Group() # Creamos un grupo contendrá todos los sprites de las balas disparadas
        self.alien = Alien(self) # Instancia de la clase Alien
        self.grupo_aliens = pygame.sprite.Group() # Creamos un grupo que contendrá todos los aliens
        self._genera_flota_aliens() # Genera un alien al iniciar el juego
        print("Juego iniciado correctamente.")

    def _genera_alien(self, pos_x, pos_y):
        """ Genera un alien y lo añade al grupo de aliens."""
        nuevo_alien = Alien(self)
        nuevo_alien.y , nuevo_alien.x = pos_y , pos_x
        nuevo_alien.rect.y, nuevo_alien.rect.x = pos_y , pos_x
        self.grupo_aliens.add(nuevo_alien)
        
    def _genera_flota_aliens(self):
        """ Genera la flota de Alien"""
        nuevo_alien = Alien(self)
        ancho_alien , alto_alien = nuevo_alien.rect.size
        pos_inicial_y = 10
        pos_inicial_x = self.parametros.ancho_pantalla - (10 + ancho_alien)

        while pos_inicial_x > 0 + (ancho_alien * 6):
            while pos_inicial_y < self.pantalla.get_height():
                self._genera_alien(pos_x=pos_inicial_x , pos_y=pos_inicial_y)
                self.grupo_aliens.add(nuevo_alien)
                pos_inicial_y += 2 * alto_alien 

            pos_inicial_y = 10
            pos_inicial_x -= 2 * ancho_alien
    
    def _comprobar_limites_pantalla_flota(self):
        """ Comprueba si algún alien de la flota ha llegado a los bordes de la pantalla."""
        for alien in self.grupo_aliens.sprites():
            if alien.comprueba_limites_pantalla():
                self._cambio_direccion_flota()
                break

    def _cambio_direccion_flota(self):
        """ Desplaza la flota a la izquierda y la dirección ."""
        for alien in self.grupo_aliens.sprites():
            alien.rect.x -= self.parametros.velocidad_descenso_alien
        self.parametros.velocidad_alien *= -1

    def bucle_principal(self):
        """ Bucle principal del juego. """    
        while True:
            self._buscaEventos()
            if self.estadisticas.juego_activo:
                self.nave.dibuja_nave()
                self._update_balas()
                self._update_aliens()   
                self._comprueba_estadisticas_finalizar_juego()
            self._actualiza_pantalla()
            self.reloj_FPS.tick(60) # Se asegura de que el bucle se ejecute 60 veces por segundo.


    def _update_balas(self):
        """ Actualiza la posición de las balas disparadas."""
        self.grupo_balas.update()
        # Comprobar colisiones entre balas y aliens
        
        if pygame.sprite.groupcollide(self.grupo_balas, self.grupo_aliens, True, True):
            self.estadisticas.aliens_destruidos += 1
        if not self.grupo_aliens:
            self.grupo_balas.empty()  # Elimina todas las balas existentes
            self._genera_flota_aliens()  # Genera una nueva flota de aliens
         
    def _update_aliens(self):  
        """ Actualiza la posición de todos los aliens de la flota."""
        self._comprobar_limites_pantalla_flota()
        self.grupo_aliens.update()
        # buscaremos colisiones entre la nave y los alien
        if pygame.sprite.spritecollideany(self.nave, self.grupo_aliens):    
            self.estadisticas.veces_nave_alcanzada += 1
            self.grupo_aliens.empty()  # Elimina todos los aliens existentes
            self.grupo_balas.empty()  # Elimina todas las balas existentes
            self._genera_flota_aliens()  # Genera una nueva flota de aliens 
            
            self.nave.center_nave() # Reposiciona la nave al inicio 
            sleep(1)  # Pausa el juego por 1 segundo
        self._si_alien_llega_fondo_pantalla()

    def _si_alien_llega_fondo_pantalla(self):          
            """ Comprueba si algún alien ha llegado al fondo de la pantalla."""
            for alien in self.grupo_aliens.sprites():
                pantalla_rect = self.pantalla.get_rect()
                if alien.rect.left <= pantalla_rect.left:
                    self.estadisticas.veces_alien_llega_fondo  += 1
                    self.grupo_aliens.empty()  # Elimina todos los aliens existentes
                    self.grupo_balas.empty()  # Elimina todas las balas existentes
                    self._genera_flota_aliens()  # Genera una nueva flota de aliens 
                    
                    self.nave.center_nave() # Reposiciona la nave al inicio 
                    sleep(1)  # Pausa el juego por 1 segundo
                    break   

    def _buscaEventos(self):
        """ Busca evento de teclado y ratón para reacionar a ellos. """
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                self.tecla_pulsada(evento)   
            elif evento.type == pygame.KEYUP:
                self.tecla_soltada(evento) 
                   
    def tecla_pulsada(self,evento):
        """Gestiona los inputs del teclado al pulsar."""

        if evento.key == pygame.K_q:
            sys.exit()
        elif evento.key == pygame.K_UP:
            self.nave.permitir_movimiento_arriba = True
        elif evento.key == pygame.K_DOWN:
            self.nave.permitir_movimiento_abajo = True
        elif evento.key == pygame.K_SPACE:
            if len(self.grupo_balas) < self.parametros.max_balas_disparadas:
                self._disparar_bala()

    def tecla_soltada(self,evento):
        """Gestiona los inputs del teclado al soltar."""
        
        if evento.key == pygame.K_UP:
            self.nave.permitir_movimiento_arriba = False
        elif evento.key == pygame.K_DOWN:
            self.nave.permitir_movimiento_abajo = False

    def _disparar_bala(self):
        """ Crea una nueva bala y la añade al grupo de sprites de las balas."""
        nueva_bala = Bala(self)
        self.grupo_balas.add(nueva_bala)
            
    def _actualiza_pantalla(self):
        """ Redibuja la pantalla a cada paso del bucle principal. """
        self.pantalla.fill(self.parametros.color_fondo) # Establece el color de fondo de la pantalla
        self.nave.dibuja_nave()

        for bala in  self.grupo_balas.sprites():  #recorremos el grupo con un bucle for para actualizar cada una de las balas disparadas.
            bala.dibuja_bala()

        for bala in self.grupo_balas.copy(): # recorremos una copia del grupo de balas para comprobar cuales han excedido los límites de la pantalla y se borran.
            if bala.rect.left >= self.parametros.ancho_pantalla:
                self.grupo_balas.remove(bala)

        self.grupo_aliens.draw(self.pantalla) # Dibuja los aliens en pantalla
        
        pygame.display.flip() # Hace visible la última pantalla dibujada. DEBE DE SER LA ULTIMA ACCCIÓN DE LA LISTA DE ACTUALIZACIONES DE LOS ELEMENTOS DE LA PANTALLA
        #print(len(self.grupo_balas))

    def _comprueba_estadisticas_finalizar_juego(self):
        """ Finaliza el juego. """
        if self.estadisticas.veces_nave_alcanzada == self.parametros.vidas_nave:
            print("¡Has sido alcanzado por un alien 3 veces! ¡Juego terminado!")
            self.estadisticas.juego_activo = False
        if self.estadisticas.veces_alien_llega_fondo == self.parametros.maximo_alien_llega_fondo:
            print("¡Has dejado que 3 aliens lleguen al fondo! ¡Juego terminado!")
            self.estadisticas.juego_activo = False  
        if self.estadisticas.aliens_destruidos == self.parametros.victoria_aliens_destruidos:
            print(f"¡Has destruido {self.parametros.victoria_aliens_destruidos} aliens! ¡Has ganado el juego!")
            self.estadisticas.juego_activo = False
run_game = Disparo_lateral()     # Instanciamos la clase principal del juego      
run_game.bucle_principal()  # Ejecutamos la función bucle principal en la instancia del juego



    