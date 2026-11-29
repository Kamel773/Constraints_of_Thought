import cadquery as cq

# Create a rectangular prism centered at the origin
result = (
    cq.Workplane("XY")
    .box(0.75, 0.0075, 0.075, centered=(True, True, True))
)

# Export as STL
result.val().exportStl("ToT.stl")