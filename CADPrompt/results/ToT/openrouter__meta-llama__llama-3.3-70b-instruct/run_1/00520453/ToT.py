from cadquery import cq

# Create a new CADQuery script
result = cq.Workplane("XY").moveTo(0, 0).lineTo(0.475745, 0).lineTo(-0.475745, 0).close().extrude(0.11183)

# Save the result to an STL file
result.val().exportStl("ToT.stl")