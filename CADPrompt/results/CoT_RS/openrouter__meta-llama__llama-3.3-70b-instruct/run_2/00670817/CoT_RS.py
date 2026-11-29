from cadquery import cq

cq.Workplane("XY").circle(0.75).extrude(0.113636).hole(diameter=0.738636).val().exportStl("CoT_RS.stl")