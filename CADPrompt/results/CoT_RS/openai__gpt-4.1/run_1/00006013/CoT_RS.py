import cadquery as cq

# Create a rectangle with length 0.42 and width 0.75, extrude by 0.015
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.42)
    .extrude(0.015)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")