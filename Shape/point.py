"""
Este módulo crea la clase Point, el cual almacena coordenadas en el plano cartesiano. 
Ademas, con los métodos get_x() y get_y() podemos acceder a los datos de forma organizada.

"""


class Point:
    def __init__(self, x: float, y: float):
        self._x = x
        self._y = y

    def get_x(self):
        return self._x

    def get_y(self):
        return self._y
