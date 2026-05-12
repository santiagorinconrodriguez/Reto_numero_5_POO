"""
Este módulo crea la clase Square heredando de Rectangle, 
ya que un cuadrado realmente es un caso especial 
de rectángulo. Así se evita repetir código y se aprovechan atributos ya existentes.

"""


from .rectangle import Rectangle
from .point import Point

class Square(Rectangle):
    def __init__(self, side, center: Point):
        super().__init__(side, side, center)

    def compute_area(self):
        return self._width ** 2

    def compute_perimeter(self):
        return 4 * self._width
