from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.42, 0.75)

# Extrude the rectangle
result = rect.extrude(0.015)

# Save the result as an STL file
result.val().exportStl("ToT.stl")