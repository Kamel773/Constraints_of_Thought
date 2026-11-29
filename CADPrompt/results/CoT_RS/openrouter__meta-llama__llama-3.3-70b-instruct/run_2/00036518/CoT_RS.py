from cadquery import cq

cq.Workplane("XY").cylinder(0.1875,0.691189).cut(
    cq.Workplane("XY").lineTo(0.208765, 0).lineTo(0, -0.208765).close().extrude(-0.691189)
).val().exportStl("CoT_RS.stl")