class Circle:
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        print(f"Circle Area: {3.14 * self.radius * self.radius}")

class Rectangle:
    def __init__(self, width, leight):
        self.width = width
        self.leight = leight

    def calculate_area(self):
        print(f"Rectangle Area: {self.width * self.leight}")

class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height
        
    def calculate_area(self):
        print(f"Triangle Area: {self.base * self.height / 2}")

        
circle1 = Circle(5)
circle1.calculate_area()

rectangle1 = Rectangle(10, 5)
rectangle1.calculate_area()

triangle1 = Triangle(10, 5)
triangle1.calculate_area()
        