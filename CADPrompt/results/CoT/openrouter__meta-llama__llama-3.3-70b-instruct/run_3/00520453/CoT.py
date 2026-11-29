from cadquery import cq

t = (cq.Workplane("XY").moveTo(0, -0.475745).lineTo(0.475745, -0.475745).lineTo(-0.475745, -0.475745).close().extrude(0.11183))
result = t.faces("<Z").fillet(0.001).val().exportStl("CoT.stl")