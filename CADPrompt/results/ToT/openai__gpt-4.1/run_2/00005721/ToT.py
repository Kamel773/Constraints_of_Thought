import cadquery as cq
import math

# Triangle parameters
length = 1.5         # base length
width = 0.73113      # vertical height
thickness = 0.00472  # extrusion depth

# Define vertices of an obtuse scalene triangle
# Place the base horizontally, center at (0,0), obtuse angle at the top
A = (-length/2, -width/2)
B = (length/2, -width/2)
# Place C above, not at the midpoint for scalene and obtuse
# Let's place it offset to the right, making angle at C obtuse
# x_C is between A_x and B_x, but not at the center
x_C = length * 0.15  # 15% from center, adjust for scalene
C = (x_C, width/2)

# Create the 2D triangle profile
triangle = cq.Workplane('XY').polyline([A, B, C, A]).close()

# Extrude to thickness
solid = triangle.extrude(thickness, both=True)

# Export STL
solid.val().exportStl("ToT.stl")