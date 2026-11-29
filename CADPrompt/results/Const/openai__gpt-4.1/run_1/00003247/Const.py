import cadquery as cq

# Define dimensions
length = 0.3
width = 0.7
height = 0.3

# Create the rectangular prism
result = cq.Workplane("XY").box(length, width, height)

# Export as STL
result.val().exportStl("Const.stl")