
# getting user inputs
y = int(input("Please enter the length of y\n"))
x = int(input("Please enter the length of x\n"))



# working out the 2 parts
radx = x/2
aor = x*y
aos = 0.5 * 3.14159265359 * aor**2
aos2 = 0.5 * 3.14159265359 * (3.14159265359/2)**2
total_area = aor + aos2 - radx

print("The area of your shape is ", total_area, "\n")

# Testing
"""
print("My assertions are:"
"\na = 1, b = 4 output = 5"
"\na = 3, b = 13 output = 48")
"""
