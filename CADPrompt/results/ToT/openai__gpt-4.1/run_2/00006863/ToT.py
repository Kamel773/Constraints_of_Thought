import cadquery as cq

# Parameters
length = 0.66788
width = 0.75
height = 0.32847

# Create the extruded rectangle, centered at the origin
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width, centered=True)
    .extrude(height)
)

# Export to STL
result.val().exportStl("ToT.stl")