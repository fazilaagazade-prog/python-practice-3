class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def scale(self, factor):
        self.width *= factor
        self.height *= factor


if __name__ == "__main__":
    r1 = Rectangle(3, 4)
    r2 = Rectangle(5, 5)
    r3 = Rectangle(2, 10)

    rectangles = [r1, r2, r3]

    biggest = rectangles[0]
    for r in rectangles:
        if r.area() > biggest.area():
            biggest = r

    print(f"Ən böyük sahə: {biggest.width} x {biggest.height} = {biggest.area()}")
    print("Kvadratdır?", r2.is_square())

    r1.scale(2)
    print("scale(2) sonra:", r1.width, r1.height)
