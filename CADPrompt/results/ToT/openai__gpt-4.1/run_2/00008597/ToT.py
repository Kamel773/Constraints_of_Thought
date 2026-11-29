import cadquery as cq

# Create a square of 1.5 x 1.5 units and extrude to 0.75 units height
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.75)
)

# Export as STL
result.val().exportStl("ToT.stl")