import cadquery as cq

# Create a rectangular prism with given dimensions, centered at the origin
length = 1.5
width = 0.83721
height = 0.07849

result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Export as STL
result.val().exportStl("CoT.stl")
