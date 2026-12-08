import graphics.rectangle as r
print("Rectangle area:",r.area(2,10))
print("Rectangle perimeter:",r.perimeter(2,10))

from graphics import circle as c
print("Circle area:",c.area(10))
print("Circle Perimeter:",c.perimeter(10))

from graphics.tgs.cuboid import area,perimeter
print("cuboid area:",area(2,10,5))
print("cuboid perimeter:",perimeter(2,10,5))

from graphics.tgs.sphere import *
print("Sphere area:",round(area(10)))
print("Sphere perimeter:",round(perimeter(10)))
