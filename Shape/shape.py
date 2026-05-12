"""
Este módulo funciona como base para las demás figuras geométricas.
ya que actúa como una plantilla general para que otras clases implementen métodos

"""


from abc import ABC
from .point import Point

class Shape(ABC):
    def __init__(self, center: Point):
        self._center = center

    def compute_area(self):
        pass

    def compute_perimeter(self):
        pass
