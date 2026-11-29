import cadquery as cq

# Create a rectangular prism with specified dimensions
length = 1.5
width = 0.83721
height = 0.07849

# The box will be centered on the origin by default
result = cq.Workplane("XY").box(length, width, height)

# Export the result to an STL file
result.val().exportStl("ToT.stl")