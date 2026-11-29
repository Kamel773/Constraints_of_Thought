import cadquery as cq

# Dimensions
length = 0.75
width = 0.0075
height = 0.075

# Create centered box
result = cq.Workplane("XY").box(length, width, height, centered=(True, True, True))

# Export to STL
result.val().exportStl("ToT.stl")