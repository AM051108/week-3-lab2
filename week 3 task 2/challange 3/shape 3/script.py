import math

# getting user inputs
g = float(input("Please enter the length of g\n"))
angle_degrees = 38

# Part 1: Semicircle area
# Area = 0.5 * pi * r^2
asem = 0.5 * math.pi * g**2

# Part 2: Triangle area
# First find the base using: base = height / tan(angle)
base_f = g / math.tan(math.radians(angle_degrees))
atri = 0.5 * base_f * g

# Combine the parts
total_area = asem + atri

print("The area of your shape is ", total_area, "\n")