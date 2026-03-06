import math


def calculate_triangle_area(d, e):

#Calculates the area of a right-angled triangle given:
#d = base
#e = hypotenuse

    if e <= d:
        return "Error: The hypotenuse (e) must be longer than the base (d)."

    # 1. Calculate the missing height (h) using Pythagous)
    height = math.sqrt(e ** 2 - d ** 2)

    # 2. Calculate the area:
    area = 0.5 * d * height

    return area


# Example usage:
base_d = float(input("Enter the length of the base (d): "))
hypotenuse_e = float(input("Enter the length of the hypotenuse (e): "))

result = calculate_triangle_area(base_d, hypotenuse_e)

if isinstance(result, str):
    print(result)
else:
    print(f"The total area of the shape is: {result:.2f}")