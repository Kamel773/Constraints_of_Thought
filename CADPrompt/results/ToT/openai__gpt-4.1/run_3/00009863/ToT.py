import cadquery as cq

# Create a box with the given dimensions and center it
result = (
    cq.Workplane('XY')
    .box(1.5, 0.83721, 0.07849, centered=(True, True, False))
)

# Export to STL
result.val().exportStl("ToT.stl")