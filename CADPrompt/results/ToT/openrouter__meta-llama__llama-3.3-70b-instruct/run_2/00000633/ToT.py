# Import the CADQuery library
from cadquery import cq

# Create a new CADQuery workplane
result = cq.Workplane("XY").rect(0.75, 0.1875).extrude(0.00391)

# Create a circular hole in the center of the rectangle
hole = cq.Workplane("XY").circle(0.12512/2).extrude(0.00391)

# Subtract the hole from the rectangular block
result = result.cut(hole)

# Save the output as an STL file
result.val().exportStl("ToT.stl")