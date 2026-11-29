from cadquery import cq

cq.Workplane("XY").circle(0.340909).extrude(0.681818).union(
    cq.Workplane("XY").circle(0.75).translate(cq.Vector(0, 0, 0.681818 - 0.252273 / 2)).extrude(0.252273)
).val().exportStl("CoT_RS.stl")