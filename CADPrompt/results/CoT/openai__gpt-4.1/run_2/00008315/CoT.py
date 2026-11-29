import cadquery as cq

# Create a rectangular prism (box) with specified dimensions, centered at the origin
result = (
    cq.Workplane("XY")
    .box(0.75, 0.0075, 0.075, centered=(True, True, True))
)

# Export to STL
result.val().exportStl("CoT.stl")
