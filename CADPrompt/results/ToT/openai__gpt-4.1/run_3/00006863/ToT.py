import cadquery as cq

# Create a centered rectangle and extrude
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(0.66788, 0.75, centered=True)
    .extrude(0.32847)
)

# Export as STL
result.val().exportStl("ToT.stl")