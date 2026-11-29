import cadquery as cq

# Define dimensions
length = 0.75    # X axis
width = 0.0075   # Y axis
height = 0.075   # Z axis

# Create the rectangular prism centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export to STL
result.val().exportStl("Const.stl")