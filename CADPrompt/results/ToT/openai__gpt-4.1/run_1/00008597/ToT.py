import cadquery as cq

# Create a 1.5 x 1.5 square and extrude to 0.75 units
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.75)
)

# Export as STL
result.val().exportStl("ToT.stl")