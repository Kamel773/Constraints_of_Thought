from cadquery import Assembly, Color
from cadquery import cq

# Create a new assembly
ass = Assembly()

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(0.75, 0.5)

# Extrude the rectangle to the specified height
rect = rect.extrude(0.375)

# Create a sketch of the semi-circle
semicircle = cq.Workplane("XY").circle(0.26785).extrude(0.375)

# Position the semi-circle on one of the longer sides of the rectangle
semicircle = semicircle.translate((0, -0.25, 0))

# Create the final object by subtracting the semi-circle from the rectangle
obj = rect.cut(semicircle)

# Export the object as an STL file
obj.val().exportStl("ToT.stl")