# Import the CadQuery library
from cadquery import cq

# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Create a new CadQuery object
trapezoid = (cq.Workplane("XY")
              .polyline([(0, 0), (length, 0), (length, width - right_margin), (0, width - left_margin)])
              .close()
              .extrude(height))

# Create the trapezoidal hole
hole = (cq.Workplane("XY")
         .polyline([(offset, offset), (length - offset, offset), (length - offset, width - right_margin - offset), (offset, width - left_margin - offset)])
         .close()
         .extrude(height))

# Subtract the hole from the trapezoid to create the final 3D object
result = trapezoid.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT.stl")