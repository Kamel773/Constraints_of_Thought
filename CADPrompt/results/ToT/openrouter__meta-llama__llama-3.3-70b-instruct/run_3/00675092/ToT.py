from cadquery import cq

# Create a new CADQuery script
result = cq.Workplane("ZX").moveTo(0, 0.75).lineTo(0.75, 0.75).lineTo(0.75, 0).close().extrude(-0.03).translate((0, 0, 0))

# Save the result to an STL file
result.val().exportStl("ToT.stl")