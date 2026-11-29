import cadquery as cq

# Create a rectangular prism with the given dimensions
length = 1.5
width = 0.83721
height = 0.07849

# Start from the origin, create a centered box
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Export to STL
result.val().exportStl("CoT.stl")
