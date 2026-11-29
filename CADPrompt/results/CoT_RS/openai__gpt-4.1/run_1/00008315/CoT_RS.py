import cadquery as cq

# Create a rectangular prism centered at the origin
length = 0.75
width = 0.0075
height = 0.075

result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export to STL
result.val().exportStl("CoT_RS.stl")