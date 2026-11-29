from cadquery import cq

cq.Workplane("XY").circle(1.31858 / 2).extrude(0.468766).union(
    cq.Workplane("XY").rect(1.5, 0.1875).extrude(0.075).translate((0, 0, 0.468766))
).val().exportStl("CoT_RS.stl")