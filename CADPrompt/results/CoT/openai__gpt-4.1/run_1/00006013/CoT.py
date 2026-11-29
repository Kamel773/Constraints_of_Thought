import cadquery as cq

# Create a rectangle with length 0.42 and width 0.75, then extrude by 0.015 units
result = (
    cq.Workplane("XY")
    .rect(0.42, 0.75)
    .extrude(0.015)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")