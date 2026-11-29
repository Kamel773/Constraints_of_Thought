import cadquery as cq

# Define dimensions
length = 0.3  # X direction
width = 0.7   # Y direction
height = 0.3  # Z direction

# Create the rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Export the solid to STL
result.val().exportStl("Const.stl")