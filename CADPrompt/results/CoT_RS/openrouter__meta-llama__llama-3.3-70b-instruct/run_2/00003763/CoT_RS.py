from cadquery import cq

cq.Workplane("XY").circle(96048).extrude(0.248985).union(
    cq.Workplane("XY").circle(0.06651).extrude(0.220645).translate((0, 0, 0.248985))
).union(
    cq.Workplane("XY").circle(0.1253535).extrude(0.070261).translate((0, 0, 0.46963))
).cut(
    cq.Workplane("XY").circle(49333).extrude(0.539891)
).val().exportStl("CoT_RS.stl")