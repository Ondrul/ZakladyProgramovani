class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        s = self.width * self.height
        print(s)

    def perimeter(self):
        o = 2* (self.width + self.height)
        print(o)

    def is_square(self):
        if self.width == self.height:
            print("Je to čtverec")
        else:
            print("Neni to čtverec")
    def scale(self, factor):
        self.width = self.width * factor
        self.height = self.height * factor
        print(f"Ctverec je ted siroky:{self.width}, a vysoky: {self.height}")
        return self.width, self.height
    def describe(self):
        s = self.width * self.height
        o = 2* (self.width + self.height)
        print(f"Obdelnik:{self.width}x{self.height} s obsahem:{s} a s obvodem: {o}")

obdelnik_1 = Rectangle(10,5)
obdelnik_1.area()
obdelnik_1.perimeter()
obdelnik_1.is_square()
obdelnik_1.scale(5)
obdelnik_1.describe()


