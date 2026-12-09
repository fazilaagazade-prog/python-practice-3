import math
def  circle_area(r):
    return math.pi * r ** 2
def rectangle_area(a, b):
    return a * b
def triangle_area(a, h):
    return a * h / 2
if __name__ == "__main__":
    print(circle_area(5))
    print(rectangle_area(10, 4))
    print(triangle_area(8, 3))