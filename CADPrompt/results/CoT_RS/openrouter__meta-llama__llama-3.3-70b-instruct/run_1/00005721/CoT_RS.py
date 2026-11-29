from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0.75, -0.365565)
result = result.lineTo(0, 0.365565).lineTo(-0.75, -0.365565).close().extrude(0.00472)
result = result.val().exportStl("CoT_RS.stl")