import cadquery as cq

# Create a square (1.5 x 1.5 units)
square = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square to a height of 0.75 units
solid = square.extrude(0.75)

# Export the solid as an STL file
solid.val().exportStl("CoT.stl")