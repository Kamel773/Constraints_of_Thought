import cadquery as cq

# Rectangular prism dimensions
length = 0.19091  # X direction
width = 0.01705   # Y direction
height = 0.75     # Z direction

# Create a box centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")