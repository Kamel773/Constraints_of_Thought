import cadquery as cq

# Create an extruded rectangle centered at the origin
result = (
    cq.Workplane("XY")
    .rect(0.66788, 0.75, centered=True)
    .extrude(0.32847)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")