import cadquery as cq

# Define dimensions (in units as specified)
length = 0.75
width = 0.0075
height = 0.075

# Create the rectangular prism (box) centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the solid to STL file
result.val().exportStl("Const.stl")