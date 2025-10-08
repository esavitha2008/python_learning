radius = input("enter radius of the cylinder")

print("you have entered the radius as ", radius)

height = input("enter the height of the cylinder")
print("you have entered the height as ", height)

# volume of the cylinder
# pi * r * r * h 


# data type changing from string to number
r = int(radius)
h = int(height)
pi = 3.14

v = pi * r * r * h
print(v)