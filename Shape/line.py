"""
Este módulo define la clase Line, que como lo hemos venido trabajando, 
representa una línea entre dos puntos. Usa la fórmula de distancia para
calcular la longitud, lo que hace que el módulo sea simple pero útil. 
También, vemos que reutiliza la clase  Point en vez de repetir coordenadas.

"""


import math
from .point import Point

class Line:
    def __init__(self, start: Point, end: Point):
        self._start = start
        self._end = end

    def compute_length(self):
        return math.sqrt(
            (self._end.get_x() - self._start.get_x())**2 +
            (self._end.get_y() - self._start.get_y())**2
        )
