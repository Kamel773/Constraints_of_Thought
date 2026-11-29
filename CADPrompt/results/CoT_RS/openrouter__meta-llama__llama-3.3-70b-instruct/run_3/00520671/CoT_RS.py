from cadquery import cq

cq.Workplane("XY").circle(0.75).extrude(0.06).circle(0.375).extrude(0.375).union(
    cq.Workplane("XY").rect(0.21, 0.45).translate((0.75/2 + 0.12, 0)).extrude(-0.06)
).val().exportStl("CoT_RS.stl")