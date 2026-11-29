from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY").rect(0.61135, 0.36026).extrude(0.33843))

# Center the object at the origin
result = result.translate((0, 0, -0.33843/2))

# Export the result to an STL file
result.val().exportStl("ToT.stl")