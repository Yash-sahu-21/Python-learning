# TO FIND THE AREA OF A CIRCLE :

# CREATING FUNCTION


def circle(radius):
    radius = float(input("Enter the radius of the circle: "))
    pi = 3.14
    area = pi * radius * radius
    print(f"The area of the circle is: {area}")
    return area
circle(2)


