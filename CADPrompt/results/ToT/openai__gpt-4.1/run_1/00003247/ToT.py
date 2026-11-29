import cadquery as cq

# Create a long rectangular prism (box) with the specified dimensions
result = cq.Workplane("XY").box(0.3, 0.7, 0.3)

# Export the result as an STL file
result.val().exportStl("ToT.stl")