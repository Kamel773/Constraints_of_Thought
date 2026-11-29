import cadquery as cq

# Create a rectangle of length 0.42 and width 0.75, then extrude by 0.015
result = (
    cq.Workplane("XY")
    .rect(0.42, 0.75)
    .extrude(0.015)
)

# Export as STL
result.val().exportStl("ToT.stl")