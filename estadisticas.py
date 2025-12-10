class Estadisiticas_juego:
    """ Clase para llevar estadísticas del juego. """
    def __init__(self, instancia_juego):
        """ Inicializa las estadísticas. """
        self.parametros = instancia_juego.parametros
        self.resetear_estadisticas()
        self.aliens_destruidos = 0
        self.veces_nave_alcanzada = 0
        self.veces_alien_llega_fondo = 0
        self.juego_activo = True  # Indica si el juego está activo o no


    def resetear_estadisticas(self):
        """ Inicializa las estadísticas que pueden cambiar durante el juego. """
        self.aliens_destruidos = 0
        self.veces_nave_alcanzada = 0