from cadquery import cq

# Create a new CadQuery assembly
res = cq.Workplane("XY").moveTo(0.464758, -0.404358).lineTo(0, -0.809016).lineTo(-0.464758, -0.404358).close().extrude(0.3) - cq.Workplane("XY").moveTo(0, -0.809016).circle(0.309838).extrude(0.3)
res.val().exportStl("CoT_RS.stl")