import cadquery as cq

# Define dimensions
length = 0.19091  # X axis
width = 0.01705   # Y axis
height = 0.75     # Z axis

# Create the rectangular prism, centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export as STL
result.val().exportStl("CoT.stl")