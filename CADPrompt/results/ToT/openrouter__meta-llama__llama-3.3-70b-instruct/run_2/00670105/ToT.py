from cadquery import cq

t = cq.Workplane("XY").moveTo(0, 0.2727275).lineTo(0.477273, 0.2727275).lineTo(0.477273, 0).lineTo(0.681818, 0).lineTo(0.477273 + 0.204545 / 2, 0.2727275 + 0.2727275).lineTo(0.477273 - 0.204545 / 2, 0.2727275 + 0.2727275).close().extrude(0.75)
t.val().exportStl("ToT.stl")