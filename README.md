## Reto n° 5
### Nombre: Brayan Santiago Rincón Rodríguez
### Curso: Programación Orientada a Objetos

Create a package with all code of class Shape, this exersice should be conducted in two ways:

- A unique module inside of package Shape
- Individual modules that import Shape in inheritates from it.

### Estructura de los módulos y el paquete:

```text
Shape/
├── __init__.py
├── line.py
├── point.py
├── rectangle.py
├── shape.py
└── square.py
|
main.py
```

### __init__.py

``` python

"""
El paquete Shape organiza todas las clases de figuras geométricas.
Tener todo separado en módulos hace que el código sea más limpio.
Además, ayuda a reutilizar clases en otros programas.

Aunque este archivo init está vacío, sigue siendo importante porque
le indica a Python que Shape debe tratarse como un paquete. 

"""

```

### line.py

``` python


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


```

### point.py

``` python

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

```
### rectangle.py

``` python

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

```

### shape.py

``` python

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
```

### square.py

``` python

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

```

### square.py

``` python

"""
Finalmente, el main sirve para probar que todas las clases funcionan correctamente. 
Aquí se crean objetos y se muestran resultados en pantalla,
separando la lógica principal del resto de módulos del paquete.

"""
import Shape.point as point
import Shape.rectangle as rectangle
import Shape.square as square

def main():
    center = point.Point(2, 1)

    rect = rectangle.Rectangle(4, 2, center)
    sq = square.Square(4, point.Point(0, 0))

    print("Área rectángulo:", rect.compute_area())
    print("Perímetro rectángulo:", rect.compute_perimeter())

    print("Área cuadrado:", sq.compute_area())
    print("Perímetro cuadrado:", sq.compute_perimeter())

if __name__ == "__main__":
    main()
```