
# getting user inputs
f = int(input("Please enter the length of f\n"))
g = int(input("Please enter the length of g\n"))
e = int(input("Please enter the length of e\n"))


# working out the 2 parts
asem = 0.5*3.14159265359*g**2
atri = 0.5*(f*g)
total_area = asem*atri

print("The area of your shape is ", total_area, "\n")

# Testing
"""
print("My assertions are:"
"\na = 1, b = 4 output = 5"
"\na = 3, b = 13 output = 48")
"""
