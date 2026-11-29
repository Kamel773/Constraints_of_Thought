import cadquery as cq

# Create a rectangular prism (box) centered at the origin
result = (
    cq.Workplane("XY")
    .box(0.75, 0.0075, 0.075, centered=(True, True, True))
)

# Export the result as an STL file
result.val().exportStl("CoT_RS.stl")