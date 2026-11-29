from cadquery import cq

cq.Workplane("XY").circle(0.283607 / 2).extrude(0.5625).faces(">Z").workplane().circle(0.133011 / 2).extrude(0.1875).val().exportStl("CoT_RS.stl")