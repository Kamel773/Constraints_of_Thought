from cadquery import cq

cq.Workplane("XY")
.rect(1.5, 0.004152)
.extrude(0.720946)
.fillet(0.077855)
.val()
.exportStl("CoT_RS.stl")