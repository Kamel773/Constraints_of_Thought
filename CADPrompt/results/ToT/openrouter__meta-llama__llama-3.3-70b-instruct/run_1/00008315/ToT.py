from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.0075).extrude(0.075)

# Center the prism at the origin
result = result.translate((0, 0, -0.075/2))

# Export the result as an STL file
result.val().exportStl("ToT.stl")