class Point:
    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y
    def __str__(self):
        return "({0}, {1})".format(self.x, self.y)
p1 = Point(2, 3)
print("p1 = ", p1)
p2 = Point(6, 8)
print("p2 = ", p2)