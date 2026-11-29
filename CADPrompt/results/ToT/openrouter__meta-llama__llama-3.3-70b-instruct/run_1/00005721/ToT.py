from cadquery import cq

cq.Workplane("XY").moveTo(0.75, -0.365565).lineTo(-0.75, -0.365565).lineTo(0, 0.5).close().extrude(0.00472).val().exportStl("ToT.stl")