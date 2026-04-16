import geometry_utils

shapes = {
        "circle_area": geometry_utils.circle_area,
        "circle_perimeter": geometry_utils.circle_perimeter,
        "rectangle_area": geometry_utils.rectangle_area,
        "rectangle_perimeter": geometry_utils.rectangle_perimeter,
        "triangle_area": geometry_utils.triangle_area,

    }

print("Available shapes: circle, rectangle, triangle")
print("Available calculations: _area, _perimeter (e.g., circle_area)")
shape = input("Enter the operation you want to perform: ")

if shape.startswith("circle"):
    r = int(input("Enter the radius of circle: "))
    print(shapes[shape](r))
elif shape.startswith("rectangle"):
    w = int(input("Enter the width of rectangle: "))
    h = int(input("Enter the height of rectangle: "))
    print(shapes[shape](w, h))
elif shape.startswith("triangle"):
    b = int(input("Enter the base of triangle: "))
    h = int(input("Enter the height of triangle: "))
    print(shapes[shape](b, h))
else:
    print("Invalid!")

