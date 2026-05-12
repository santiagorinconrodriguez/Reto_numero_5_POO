"""
Aquí se implementa la clase Rectangle, que hereda de Shape. El módulo calcula área,
perímetro y además verifica si un punto está dentro del rectángulo. Además,
aprovecha la herencia y reutiliza el centro definido en la clase padre.

"""



from .shape import Shape
from .point import Point

class Rectangle(Shape):
    def __init__(self, width, height, center: Point):
        super().__init__(center)
        self._width = width
        self._height = height

    def compute_area(self):
        return self._width * self._height

    def compute_perimeter(self):
        return 2 * (self._width + self._height)

    def is_point_inside(self, point: Point):
        half_w = self._width / 2
        half_h = self._height / 2

        cx = self._center.get_x()
        cy = self._center.get_y()

        return (
            cx - half_w <= point.get_x() <= cx + half_w and
            cy - half_h <= point.get_y() <= cy + half_h
        )
