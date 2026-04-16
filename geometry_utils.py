def circle_area(radius):
    if radius <= 0:
        return "Radius should be positive"
    return "Circle area : ", 3.14 * 3.14 * radius


def circle_perimeter(radius):
    if radius <= 0:
        return "Radius should be positive"
    return 2 * 3.14 * radius


def rectangle_area(width, height):
    if width <= 0  or height <= 0:
        return "Width and height should be positive"
    return "Rectangle area : ", width * height


def rectangle_perimeter(width, height):
    if width <= 0  or height <= 0:
        return "Width and height should be positive"
    return 2 * width + 2 * height


def triangle_area(base, height):
    if base <= 0 or height <= 0:
        return "Base and height should be positive"
    return "Triangle area : " , base * height / 2
