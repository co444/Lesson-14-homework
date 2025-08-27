import math

def radius_from_area(area):
    radius = math.sqrt(area / math.pi)
    return radius

area = int(input("Enter the area of the circle"))
print(f"Radius from area {area} is: {radius_from_area(area):.2f}")