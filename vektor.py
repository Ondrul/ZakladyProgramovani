import math
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def lenght(self):
        d = math.sqrt(self.x*self.x + self.y*self.y )
        print(d)
        return d




