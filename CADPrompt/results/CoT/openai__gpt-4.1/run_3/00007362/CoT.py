import cadquery as cq

# Dimensions
length = 0.75     # X axis
width = 0.06429   # Y axis
height = 0.03929  # Z axis

# Create a rectangular prism centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export to STL
result.val().exportStl("CoT.stl")