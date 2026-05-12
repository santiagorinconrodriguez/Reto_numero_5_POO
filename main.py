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
