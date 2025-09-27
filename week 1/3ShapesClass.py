class Shape:
    def __init__(self):
        return
    def area(self):
        return 0
    
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
    
rec = Rectangle(10,20)
circ = Circle(10)

print("Area of Rectangle:", rec.area())
print("Area of Circle:", circ.area())