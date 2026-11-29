from cadquery import cq

# Create a new CADQuery workspace
result = cq.Workplane("ZX").lineTo(0.75, 0).lineTo(0, 0.75).close().extrude(0.03).translate((0, -0.75/2, 0))
result.val().exportStl("ToT.stl")