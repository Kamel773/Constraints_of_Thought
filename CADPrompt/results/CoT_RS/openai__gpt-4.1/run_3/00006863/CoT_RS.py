import cadquery as cq

# Create a centered rectangle in the XY plane
result = (
    cq.Workplane("XY")
    .rect(0.66788, 0.75, centered=True)
    .extrude(0.32847)
)

# Export the result to an STL file
result.val().exportStl("CoT_RS.stl")