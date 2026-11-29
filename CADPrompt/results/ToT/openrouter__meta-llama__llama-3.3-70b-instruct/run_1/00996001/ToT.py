from cadquery import cq

table = (cq.Workplane("XY")
           .rect(0.083333, 0.475)
           .extrude(0.475)
           .faces("<Z")
           .fillet(0.025)
           .workplane(offset=0.475)
           .rect(0.416667, 0.025).extrude(0.475)
           .workplane(offset=-0.475)
           .circle(0.06875).cutThruAll())
table.val().exportStl("ToT.stl")