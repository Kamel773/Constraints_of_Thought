from cadquery import cq

# Create a new CADQuery script
result = cq.Workplane("XY").moveTo(0, 0.09375).lineTo(0.15, 0.09375).lineTo(0.15, -0.09375).lineTo(0, -0.09375).close().extrude(0.75)
result = result.faces("<Z").fillet(0.01)
result.val().exportStl("ToT.stl")